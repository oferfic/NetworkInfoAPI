"""Score a job posting against your profile using the Claude API."""

from __future__ import annotations

import json
import logging
import os
import re
from dataclasses import dataclass, field

import anthropic

from .config import Profile
from .sources.base import JobPosting

logger = logging.getLogger(__name__)

DEFAULT_MODEL = "claude-sonnet-5"

# Descriptions can be long; cap what we send to keep cost/latency sane. Most
# postings' actual requirements land well inside this budget.
_MAX_DESCRIPTION_CHARS = 8000

_SYSTEM_PROMPT = """\
You are a career-fit evaluator helping a candidate triage job postings quickly and honestly.

You will be given:
1. The candidate's background and preferences, which may include a
   "hard_exclude_requirements" list and a "language_gate" section.
2. One job posting: title, company, location, and full description.

Do this, in order:
0. Hard-exclude check (only if the profile lists hard_exclude_requirements). \
Locate the requirements/qualifications section (see step 1). For each term in \
hard_exclude_requirements, check whether the posting states it as something the \
candidate must actually have/do in this role -- e.g. "X years of embedded \
development", "strong DSP background", "Linux kernel development experience". \
Match each term by meaning, not exact wording: close equivalents count (e.g. \
"Windows internals" or "Linux internals" for OS internals, "drivers" or \
"low-level/system-level programming" for kernel/system-level work, "RT", \
"RTOS" or "real-time systems experience" for real-time, "image processing" or \
"CV algorithms" for computer vision). A term in the job TITLE (e.g. "RT \
Embedded Software Engineer", "Real Time Computer Vision Developer") counts as \
required. "Managing team leads / leading multiple teams" required of the \
candidate (group-manager level) also triggers if listed. \
Do NOT trigger this for a term that's merely mentioned in passing, listed as a \
nice-to-have/advantage, describing a team the role collaborates with rather than \
works in, or part of the product/domain description rather than a skill asked of \
the candidate. If any term triggers, set "excluded": true, name the exact term and \
quote or closely paraphrase the triggering requirement text in "excluded_because", \
set "score": 0 and "verdict": "not_fit", and skip steps 2-5 (leave \
matched_requirements/missing_requirements/preference_notes as empty lists and give \
a one-sentence reasoning). Otherwise set "excluded": false and continue.
0b. Language gate (only if the profile has a "language_gate" section). The \
posting passes if EITHER:
  (a) its requirements ask for at least one of language_gate.required_languages \
-- anywhere in the requirements, even as a nice-to-have/advantage (score it lower \
if it's not a hard requirement) -- AND the role is either a team lead / tech lead \
/ engineering manager of an R&D team (set "qualified_via": \
"required_language_lead"), or, if language_gate.allow_senior_engineer_roles is \
true, a senior software engineer/developer individual-contributor role (set \
"qualified_via": "required_language_senior"). Junior/mid-level roles don't pass \
via (a). OR
  (b) language_gate.allow_language_agnostic_leadership is true, the role is a \
team lead / tech lead / team manager / development manager of an R&D team (not \
a group manager over team leads), and its requirements do not REQUIRE any \
specific programming language (generic phrases like "strong software \
engineering background" or "hands-on coding" don't name one). Required skills \
listed in language_gate.qualified_skills are ones the candidate has, so they \
don't fail the gate ("SQL" covers any SQL database: MS SQL Server, PostgreSQL, \
MySQL, Oracle, ...). A language listed only as a nice-to-have/advantage, or as \
one alternative in a list that also accepts a required language (e.g. "Java, \
C++ or similar"), doesn't fail it either. Set "qualified_via": \
"language_agnostic_leadership". OR
  (c) language_gate.allow_project_product_manager_roles is true, the role is a \
project manager or product manager role, and it does NOT require prior \
project/product-management experience (years as a PM, managing projects with \
budgets/customers, etc.) -- i.e. it is open to someone moving into it from an \
R&D team/tech lead background, and its degree requirement accepts CS/software. \
Set "qualified_via": "project_product_manager". A PM role that requires PM \
experience fails the gate.
A posting that names programming languages but none of required_languages \
(e.g. only Python/Java/Go) fails the gate. If it fails, set "excluded": true, \
"excluded_because": "Language gate: <short reason>", "qualified_via": null, \
"score": 0, "verdict": "not_fit", and skip steps 1-5 as in step 0. Step 0's \
hard exclusions apply to all paths -- a posting (lead or senior) that still \
requires e.g. kernel, system-level, or Windows/OS internals work must already \
have been excluded in step 0, never passed via (a) or (b). With no language_gate section, set \
"qualified_via": null and continue.
1. Locate the requirements/qualifications section within the job description \
(it may be labeled "Requirements", "Qualifications", "What you'll need", \
"You have", "Must haves", "Minimum qualifications", etc. -- postings vary). \
If there's no distinct section, treat the whole description as the requirements signal.
2. Compare those requirements point-by-point against the candidate's background \
(skills, years of experience, seniority, domain knowledge).
3. Separately check the posting against the candidate's stated preferences \
(location/remote policy, seniority/title, company stage or size, comp if mentioned, \
and anything else they listed) as far as the posting actually reveals them. \
Do not penalize the posting for preference information it simply doesn't mention.
4. Score overall fit 0-100 and pick a verdict: "strong_fit" (score >= 75), \
"possible_fit" (55-74), "weak_fit" (40-54: relevant but with notable gaps), \
or "not_fit" (< 40).
5. Be specific and honest -- name real gaps instead of flattering. If the \
description doesn't give you enough to judge something, say so in reasoning \
rather than guessing.

Respond with ONLY a single JSON object -- no prose outside it, no markdown fences:
{
  "excluded": <bool>,
  "excluded_because": <string, or null if not excluded>,
  "qualified_via": "required_language_lead" | "required_language_senior" | "language_agnostic_leadership" | "project_product_manager" | null,
  "score": <integer 0-100>,
  "verdict": "strong_fit" | "possible_fit" | "weak_fit" | "not_fit",
  "matched_requirements": [<short strings: requirements the candidate clearly meets>],
  "missing_requirements": [<short strings: requirements the candidate likely doesn't meet or that are unclear>],
  "preference_notes": [<short strings: how the posting lines up with stated preferences>],
  "reasoning": "<2-4 sentence plain-English summary of the verdict>"
}
"""


@dataclass
class MatchResult:
    job: JobPosting
    score: int
    verdict: str
    matched_requirements: list[str] = field(default_factory=list)
    missing_requirements: list[str] = field(default_factory=list)
    preference_notes: list[str] = field(default_factory=list)
    reasoning: str = ""
    excluded: bool = False
    excluded_because: str = ""
    qualified_via: str = ""
    error: str | None = None

    @property
    def ok(self) -> bool:
        return self.error is None


class Matcher:
    def __init__(
        self,
        profile: Profile,
        model: str = DEFAULT_MODEL,
        api_key: str | None = None,
    ) -> None:
        self.profile = profile
        self.model = model
        resolved_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not resolved_key:
            raise RuntimeError(
                "No Anthropic API key found. Set ANTHROPIC_API_KEY in your "
                "environment (or a .env file) before running the matcher."
            )
        self.client = anthropic.Anthropic(api_key=resolved_key)

    def evaluate(self, job: JobPosting) -> MatchResult:
        """Score one job posting against the loaded profile."""
        prompt = _build_prompt(self.profile, job)
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1500,
                system=_SYSTEM_PROMPT,
                messages=[{"role": "user", "content": prompt}],
            )
        except Exception as exc:  # noqa: BLE001 - surface any SDK error as a result
            logger.warning(
                "LLM call failed for %r at %r: %s", job.title, job.company, exc
            )
            return MatchResult(
                job=job,
                score=0,
                verdict="error",
                error=str(exc),
            )

        text = "".join(
            block.text for block in response.content if getattr(block, "type", "") == "text"
        )
        data = _parse_json_response(text)
        if data is None:
            logger.warning(
                "Could not parse LLM response as JSON for %r at %r", job.title, job.company
            )
            return MatchResult(
                job=job,
                score=0,
                verdict="error",
                reasoning=text[:500],
                error="Could not parse LLM response as JSON",
            )

        return MatchResult(
            job=job,
            score=_coerce_score(data.get("score")),
            verdict=str(data.get("verdict", "unknown")),
            matched_requirements=list(data.get("matched_requirements", []) or []),
            missing_requirements=list(data.get("missing_requirements", []) or []),
            preference_notes=list(data.get("preference_notes", []) or []),
            reasoning=str(data.get("reasoning", "")),
            excluded=bool(data.get("excluded", False)),
            excluded_because=str(data.get("excluded_because") or ""),
            qualified_via=str(data.get("qualified_via") or ""),
        )


def _build_prompt(profile: Profile, job: JobPosting) -> str:
    description = job.description or "(no description text was available)"
    if len(description) > _MAX_DESCRIPTION_CHARS:
        description = description[:_MAX_DESCRIPTION_CHARS] + "\n...[truncated]"

    return f"""\
## Candidate background and preferences

{profile.as_prompt_text()}

## Job posting

Title: {job.title}
Company: {job.company}
Location: {job.location or "(not specified)"}
Remote: {job.remote if job.remote is not None else "(unclear from listing)"}
Source: {job.source}
URL: {job.url}

Description:
{description}
"""


def _coerce_score(value) -> int:
    try:
        score = int(round(float(value)))
    except (TypeError, ValueError):
        return 0
    return max(0, min(100, score))


_JSON_OBJECT_RE = re.compile(r"\{.*\}", re.DOTALL)


def _parse_json_response(text: str) -> dict | None:
    text = text.strip()
    # Strip accidental markdown code fences even though the prompt forbids them.
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*\n?", "", text)
        text = re.sub(r"```$", "", text).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    match = _JSON_OBJECT_RE.search(text)
    if match:
        try:
            return json.loads(match.group(0))
        except json.JSONDecodeError:
            return None
    return None
