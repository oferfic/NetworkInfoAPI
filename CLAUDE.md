# Claude instructions for this repo

## job_matcher round reports (`job_matcher/reports/<date>-rd-lead-cpp-israel-roundN.md`)

When asked for a new round report:

- **Pull first** (`git pull`). Rounds are also generated from other sessions; take the next round number and deduplicate against every existing `job_matcher/reports/*.md`.
- **One report, all sources.** Each round MUST include results from ALL accessible job sources in a single report — LinkedIn, Greenhouse board API, Lever API, **Elbit's own feed** (`https://elbitsystemscareer.com/cron/jobs.json`, `area` Center/Sharon/Shfela), getajob.careers, Drushim, and any other board reachable without login. Never a LinkedIn-only round, never separate per-platform reports, and don't wait to be reminded. IAI's site blocks bots — cover IAI via LinkedIn.
- **Hebrew searches too.** On LinkedIn and Drushim, run Hebrew queries in addition to English ones — at least ראש צוות פיתוח, ראש/ת צוות תוכנה, מוביל/ה טכנולוגי/ת, ראש צוות C++, מפתח/ת C++ בכיר/ה, מנהל/ת פרויקט תוכנה, מנהל/ת מוצר. Many Israeli postings are Hebrew-only and English keywords miss them.
- **Finance & enterprise employers' own career sites.** Also check their own career pages (many post only there): credit cards (CAL, Isracard, Max), banks (Hapoalim, Leumi, Discount, Mizrahi-Tefahot, First International), insurers (Migdal, Harel, Clal, Phoenix, Menora), and also search LinkedIn by these company names. If a site blocks bots (CAL does), ask the user for a HAR export of the jobs page, as with IAI, and read it from `iai_import/`-style folders (HAR files are gitignored).
- **Read each candidate posting** (requirements, not just the title) before including it.
- **Filters** (see `job_matcher/profile.example.yaml` `language_gate` / `hard_exclude_requirements`):
  - (a) requires C++ (even as an advantage, scored lower) AND role is R&D Team/Tech Lead **or** Senior SW Engineer/Developer; OR
  - (b) R&D Team/Tech Lead whose requirements name no specific programming language; OR
  - (c) Project/Product Manager role (any source) that does **not** require prior project/product-management experience — i.e. it allows a move from R&D lead — and accepts a CS degree. Drop PM roles that require PM experience.
  - Drop postings (from ANY source) that *require* (not merely list as nice-to-have) embedded, DSP, kernel, drivers, system-level/low-level work, OS/Windows/Linux internals, GPU/HW accelerators, HW-SW interaction, **real-time (RT/RTOS)**, **computer vision / image processing**, or robotics/control systems. A term in the job title counts as required. A term that appears only in the job description/about/duties text — not in the formal requirements section — does NOT count as required (e.g. VAST Data round 1: "mastery of modern C/C++ and Linux internals" in the description only).
  - Drop Group-Manager-level roles that require managing team leads, and hardware/RF/system-integration roles (not software).
  - Location: center Israel only (exclude Haifa and north, Jerusalem, Beer Sheva and south; Ashdod is acceptable as the southern edge). Drop closed postings.
- **Layout:** `## Strong fit` / `## Possible fit` / `## Weak fit`, each split into `### C++ Team/Tech Lead`, `### C++ Senior`, `### Team/Tech Lead, no specific SW language`, `### Project / Product Manager`. Omit empty levels/subsections. No "checked and dropped" section; keep entries short.
- **Commit and push** the report when done.
