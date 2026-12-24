# Company coverage list (maintained by Claude each round)

Every round checks each company's **own** careers site in addition to the job
portals, and **adds newly discovered employers** to this list (see CLAUDE.md).
Claude maintains this file; the user doesn't need to.

**Method** column — how to read the company's jobs:
- `gh:<token>` — Greenhouse API `boards-api.greenhouse.io/v1/boards/<token>/jobs?content=true` (verified 2026-12-24 to have Israeli jobs).
- `lever:<co>` — Lever API `api.lever.co/v0/postings/<co>`.
- `feed` — public JSON feed (URL in Notes).
- `chrome` — open the careers page in Chrome (Claude in Chrome); use for sites that block automated access.
- `har` — fallback when Chrome isn't available: ask the user for a HAR export.
- `discover` — careers URL / platform not yet known: find it (web search, the company site, Comeet / LinkedIn company page), then fill in URL and method here.

When a round finds a company's URL or method, update its row. When a portal
(LinkedIn, Drushim, getajob, ...) shows a relevant role at an employer not
listed here, add the employer. Remove a company only if it stops hiring in
Israel.

## Defense & aerospace

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| Elbit Systems | https://elbitsystemscareer.com/jobs | feed | `https://elbitsystemscareer.com/cron/jobs.json`, `area` Center/Sharon/Shfela |
| IAI | https://jobs.iai.co.il/jobs/ | chrome | blocks bots; full feed at `.../wp-content/themes/tyco-wp/assets/json/jobs.json`; cite job code |
| Rafael | — | discover | most sites in the north; keep only central ones |
| Bagira Systems | — | discover | Modi'in; simulation |
| Uvision | — | discover | Emek Hefer |
| Kela Technologies | — | discover | Tel Aviv; defense C2 |
| ThirdEye Systems | — | discover | Netanya |
| Synergy Integration | — | discover | Center; simulation |
| D-Fend Solutions | — | discover | Ra'anana |
| Controp | — | discover | Kfar Saba |
| XTEND | — | discover | Tel Aviv |

## Finance, insurance & payments

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| CAL | https://www.cal-online.co.il/about/jobs/ | chrome | blocks bots (400 / empty page headless); Hebrew |
| Isracard | — | discover | |
| Max | — | discover | |
| Bank Hapoalim | — | discover | |
| Bank Leumi | — | discover | |
| Discount Bank | — | discover | |
| Mizrahi-Tefahot | — | discover | |
| First International Bank | — | discover | |
| Migdal | — | discover | |
| Harel | — | discover | |
| Clal | — | discover | |
| Phoenix | — | discover | |
| Menora Mivtachim | — | discover | |
| SHVA | — | discover | Holon; payments, C/C++ |
| Payoneer | — | gh:payoneer | |
| Riskified | — | gh:riskified | |
| Forter | — | gh:forter | |
| Earnix | — | discover | Ramat Gan |

## Enterprise software, telecom & cyber

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| Check Point | — | discover | many C++/network roles |
| Palo Alto Networks (incl. CyberArk) | — | discover | |
| NICE | — | gh:nice | Ra'anana |
| Amdocs | — | discover | Ra'anana |
| RADCOM | — | discover | |
| Cato Networks | — | gh:catonetworks | |
| Thales / Imperva | — | discover | Tel Aviv |
| Semperis | — | discover | |
| Island | — | discover | |
| Claroty | — | discover | |
| Axonius | — | gh:axonius | |
| Transmit Security | — | gh:transmitsecurity | |
| Orca Security | — | gh:orcasecurity | |
| Torq | — | gh:torq | |
| Apiiro | — | gh:apiiro | |
| BigID | — | gh:bigid | |
| Legit Security | — | discover | |
| Upwind | — | discover | |
| JFrog | — | gh:jfrog | Netanya / Tel Aviv |
| Similarweb | — | gh:similarweb | |
| AppsFlyer | — | gh:appsflyer | Herzliya |
| Taboola | — | gh:taboola | |
| Yotpo | — | gh:yotpo | |
| Via | — | gh:via | |
| Connecteam | — | gh:connecteam | |
| Fireblocks | — | gh:fireblocks | |
| Datadog | — | gh:datadog | |
| WalkMe | — | lever:walkme | |
| Kaltura | — | discover | |
| Earnix | — | discover | |
| Zadara | — | discover | |
| Commit | — | discover | Petah Tikva |
| Pixellot | — | discover | |
| Aidoc | — | discover | |

## Storage, data & infrastructure (C++-heavy)

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| Infinidat | — | discover | Herzliya; C++ roles each round |
| VAST Data | — | discover | |
| WEKA | — | discover | |
| ScyllaDB | — | discover | |
| Redis | — | discover | |
| Nebius | — | gh:nebius | YDB / Chromium C++ |
| Lightbits | — | discover | |
| Pliops | — | discover | |
| Medulla (recruiter) | — | discover | posts C++ manager roles |

## Semiconductors, hardware-adjacent & large tech (software roles only)

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| NVIDIA (incl. Mellanox) | — | discover | Yokneam roles excluded (north) |
| Applied Materials | — | discover | Rehovot |
| Apple | — | discover | Herzliya |
| Intel | — | discover | central sites only |
| Mobileye | — | discover | Jerusalem excluded; Petah Tikva / Ramat Gan OK |
| Ceva | — | discover | Ra'anana |
| Parallel Wireless | — | discover | Kfar Saba |
| LiveU | — | discover | Kfar Saba |
| Cisco | — | discover | |
| Siemens EDA | — | discover | Airport City |
| Medtronic | — | discover | Kfar Saba |
| Amazon / AWS | — | discover | |
| Microsoft | — | discover | |
| Google | — | discover | |

## Trading & quant

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| Final | — | discover | Herzliya / Ramat HaSharon |
| WorldQuant | — | gh:worldquant | Ramat Gan |
