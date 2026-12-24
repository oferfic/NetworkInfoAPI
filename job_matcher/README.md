# Job Matcher

A small CLI that pulls open R&D/tech job postings from public job-board
APIs and scores each one against your background and preferences using
Claude, focusing specifically on how well you match the requirements
section.

## How it works

1. You describe your background and preferences once, in `profile.yaml`.
2. You list which companies/boards to pull from in `sources.yaml`
   (Greenhouse and Lever company boards, Elbit Systems' careers feed, plus
   RemoteOK), with optional
   keyword filters to control volume.
3. `job_matcher run` fetches postings, sends each one (title + full
   description) to Claude alongside your profile, and asks it to locate the
   requirements section, compare it to your background, and rate the fit.
4. You get a Markdown report (and optionally raw JSON), grouped by fit
   level (Strong / Possible / Weak) and, within each, by category (C++
   Team/Tech Lead, C++ Senior, Team/Tech Lead with no specific SW language,
   Project / Product Manager),
   ranked by score, with per-posting matched requirements, gaps, and
   preference notes. Empty levels/categories are omitted.

Postings that explicitly require something you've hard-excluded (via
`hard_exclude_requirements` in `profile.yaml`, e.g. `embedded`, `DSP`,
`kernel`, `OS internals`, `Windows internals`, `system-level`, `real-time`,
`computer vision`) are left out of the report entirely -- not scored, not
listed anywhere -- see the comments in `profile.example.yaml`. These apply to
every source, and a term in the job *title* (e.g. "RT Embedded …", "Real Time
Computer Vision …") counts as required. Group-manager roles that require
managing team leads are excluded the same way.

An optional `language_gate` in `profile.yaml` keeps a posting only if it
requires one of your `required_languages` (e.g. C++) and is a team/tech lead
role -- or, with `allow_senior_engineer_roles: true`, a senior software
engineer/developer role -- **or** -- with
`allow_language_agnostic_leadership: true` -- it's a team/tech lead role
whose requirements name no programming language at all -- **or** -- with
`allow_project_product_manager_roles: true` -- it's a project/product manager
role that does not require prior PM experience (open to an R&D lead moving
in). Postings that name
only other languages are dropped the same way as hard exclusions. Hard
exclusions apply to all paths, so a lead or senior role is still dropped if
it *requires* kernel, system-level, or OS/Windows internals work (as a
nice-to-have it's fine).

No scraping, no browser automation, no ToS-risky sites -- only public JSON
feeds: the APIs Greenhouse, Lever, and RemoteOK expose for their job boards,
and the feed Elbit's own careers site loads its jobs from.

## Round reports (`reports/*-roundN.md`) — mandatory rules

Each round report **MUST** combine the results of **all** accessible job
sources in a **single** report file. Never produce a LinkedIn-only round, and
never split one round into separate per-platform reports. Sources to cover
every round:

- LinkedIn job search pages and postings
- Greenhouse public board API for Israeli tech companies
  (`boards-api.greenhouse.io/v1/boards/<token>/jobs?content=true`)
- Lever public postings API (`api.lever.co/v0/postings/<company>`)
- **Elbit Systems' own careers feed**
  (`https://elbitsystemscareer.com/cron/jobs.json`, ~500+ jobs with full
  descriptions; keep `area` Center / Sharon / Shfela). Read each relevant
  posting and apply the hard exclusions (real-time, computer vision,
  embedded, ...).
- getajob.careers (Israeli tech-lead listings), Drushim.co.il
- Hebrew queries as well as English ones on LinkedIn and Drushim (e.g. ראש צוות
  פיתוח, מוביל/ה טכנולוגי/ת, מנהל/ת פרויקט תוכנה) -- many postings are
  Hebrew-only.
- Finance and enterprise employers' own career sites (CAL, Isracard, Max, the
  major banks and insurers), which often post only there. Sites that block
  bots are covered from a HAR export the user saves in a browser.
- Any other board reachable without login. Indeed and Glassdoor block
  automated access; Comeet needs per-company tokens; IAI's own site
  (jobs.iai.co.il) blocks bots, so IAI roles come via LinkedIn.

The coded `job_matcher run` covers Greenhouse, Lever, RemoteOK and Elbit, so
a round produced by hand must add LinkedIn and the other boards itself. Deduplicate against
all earlier `reports/*.md` and use the Strong / Possible / Weak fit layout
described above.

## Setup

```bash
cd job_matcher
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp profile.example.yaml profile.yaml     # fill in your background/preferences
cp sources.example.yaml sources.yaml     # list the companies/boards to search
cp .env.example .env                     # add your ANTHROPIC_API_KEY
```

Edit `profile.yaml` and `sources.yaml` -- see the comments in each example
file for the fields the matcher prompt makes best use of, and how to find a
company's Greenhouse/Lever board token from its careers page.

## Run

```bash
python -m job_matcher.cli run
```

Options:

```
--profile PATH         path to profile.yaml (default: profile.yaml)
--sources PATH         path to sources.yaml (default: sources.yaml)
--output PATH          markdown report path (default: auto-named into
                        --reports-dir as <date>-rd-lead-cpp-israel-round<N>.md,
                        N picked automatically from what's already there)
--reports-dir PATH     directory for round-numbering and the auto-named
                        report (default: reports; ignored if --output is set)
--json-output PATH     also write raw results as JSON
--model MODEL_ID       Claude model to use (default: claude-sonnet-5)
--limit N              cap how many postings get evaluated (useful for a dry run)
--delay SECONDS        sleep between LLM calls
-v, --verbose          debug logging
```

Example: a quick, cheap dry run against just a few postings before
committing to a full pass:

```bash
python -m job_matcher.cli run --limit 5 -v
```

## Adding job sources

- **Greenhouse**: find the company's careers URL, e.g.
  `https://job-boards.greenhouse.io/<token>` -- add `<token>` under
  `greenhouse_boards` in `sources.yaml`.
- **Lever**: find the company's careers URL, e.g.
  `https://jobs.lever.co/<company>` -- add `<company>` under
  `lever_companies`.
- **RemoteOK**: set `remoteok.enabled: true` and list tags (e.g. `backend`,
  `senior`) under `remoteok.tags`; RemoteOK is a single shared feed, so this
  is more of a broad supplement than a per-company source.
- **Elbit Systems**: set `elbit.enabled: true` and list the regions to keep
  under `elbit.areas` (feed values: Center, Sharon, Shfela, North, Haifa,
  South, Jerusalem Area). `elbit.max_jobs` overrides `max_jobs_per_source`,
  since the feed holds hundreds of postings.

Other boards with a public, unauthenticated JSON API (e.g. Ashby,
SmartRecruiters) can be added the same way -- drop a new module in
`job_matcher/sources/` that returns a list of `JobPosting`, matching the
shape of `greenhouse.py` or `lever.py`, and wire it into `cli.py`'s
`_fetch_all`.

## Notes on cost

Each posting costs one Claude API call. `keywords` / `exclude_keywords` in
`sources.yaml` filter by title *before* any LLM call, so tighten those
first if you want to control spend. `--limit` and `--delay` are there for
the same reason during testing.

## Tests

```bash
pip install pytest
pytest
```

Tests mock all HTTP and LLM calls -- no network or API key required to run
them.
