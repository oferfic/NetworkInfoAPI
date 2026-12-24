# Company coverage list (maintained by Claude each round)

Every round checks each company's **own** careers site in addition to the job
portals, and **adds newly discovered employers** to this list (see CLAUDE.md).
Claude maintains this file; the user doesn't need to.

**Method** column — how to read the company's jobs:
- `gh:<token>` — Greenhouse API `boards-api.greenhouse.io/v1/boards/<token>/jobs?content=true` (verified 2026-12-24 to have Israeli jobs).
- `lever:<co>` — Lever API `api.lever.co/v0/postings/<co>`.
- `feed` — public JSON feed (URL in Notes).
- `lever-eu:<co>` — `api.eu.lever.co/v0/postings/<co>?mode=json`; `ashby:<co>` — `api.ashbyhq.com/posting-api/job-board/<co>`.
- `workday` — POST `https://<host>/wday/cxs/<tenant>/<site>/jobs` with a JSON search body.
- `comeet` / `direct` — the page itself loads over plain HTTP.
- `chrome` — open the careers page in Chrome (Claude in Chrome); use for sites that block automated access.
- `har` — fallback when Chrome isn't available: ask the user for a HAR export.
- `discover` — careers URL / platform not yet known: find it (web search, the company site, Comeet / LinkedIn company page), then fill in URL and method here.

When a round finds a company's URL or method, update its row. When a portal
(LinkedIn, Drushim, getajob, ...) shows a relevant role at an employer not
listed here, add the employer. Remove a company only if it stops hiring in
Israel.

**Excluded employers** — never access their sites, never list their jobs, never
add them back: **SHVA** (שב"א).

## Defense & aerospace

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| Elbit Systems | https://elbitsystemscareer.com/jobs | feed | `https://elbitsystemscareer.com/cron/jobs.json`, `area` Center/Sharon/Shfela |
| IAI | https://jobs.iai.co.il/jobs/ | chrome | blocks bots; full feed at `.../wp-content/themes/tyco-wp/assets/json/jobs.json`; cite job code |
| Rafael | https://career.rafael.co.il/search/ | chrome | blocks bots; region filter; only Tel Aviv / Givatayim sites are central |
| Bagira Systems | — | discover | Modi'in; simulation |
| Uvision | — | discover | Emek Hefer |
| Kela Technologies | — | discover | Tel Aviv; defense C2 |
| ThirdEye Systems | — | discover | Netanya |
| Synergy Integration | — | discover | Center; simulation |
| D-Fend Solutions | — | discover | Ra'anana; roles appear on getajob |
| Controp | — | discover | Kfar Saba |
| XTEND | — | discover | Tel Aviv; roles appear on LinkedIn |
| Sentrycs | https://sentrycs.com/careers/ | comeet | Tel Aviv; C++ |
| DRS RADA | — | discover | Netanya |
| Airobotics | — | discover | Petah Tikva |

## Finance, insurance & payments

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| CAL | https://www.cal-online.co.il/about/jobs/ | chrome | blocks bots (400 / empty page headless); Hebrew |
| Isracard | https://www.isracard.co.il/career/jobs | chrome | Hebrew |
| Max | https://www.max.co.il/jobs/lobby | har | jobs page asks automated visitors to identify themselves in a form; not opened — ask the user for a HAR |
| Bank Hapoalim | https://www.bankhapoalim.co.il/he/jobs-site/lobby | chrome | Hebrew |
| Bank Leumi | https://www.leumi.co.il/he/leumi_main/searchjobs | chrome | Hebrew |
| Discount Bank | https://www.discountbank.co.il/jobs/ | feed | Oracle API `https://ehsb.fa.em2.oraclecloud.com/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList&finder=findReqs;siteNumber=CX_3001,limit=100` |
| Mizrahi-Tefahot | https://www.mizrahi-tefahot.co.il/about-mizrahi-tefahot-he/career/open-jobs/ | chrome | mostly branch roles |
| First International Bank | https://www.fibi.co.il/private/general/about/jobs/jobsmataf/ | direct | plain HTML; IT arm is MATAF |
| Migdal | https://www.migdal.co.il/ | chrome | jobs link in the footer (adamtotal) |
| Harel | https://www.harel-group.co.il/careers | chrome | open-positions link (adamtotal) |
| Clal | https://www.clalbit.co.il/careers/ | chrome | technology tab |
| Phoenix | https://www.fnx.co.il/career/open-positions/ | chrome | blocks bots |
| Menora Mivtachim | https://www.menoramivt.co.il/job-posting/jobs | chrome | all-jobs link (adamtotal) |
| Payoneer | — | gh:payoneer | |
| Riskified | — | gh:riskified | |
| Forter | — | gh:forter | |

## Enterprise software, telecom & cyber

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| Check Point | — | discover | many C++/network roles |
| Palo Alto Networks (incl. CyberArk) | https://paloaltonetworks.wd5.myworkdayjobs.com/panwexternalcareers | workday |  |
| NICE | — | gh:nice | Ra'anana |
| Amdocs | — | discover | Ra'anana |
| RADCOM | — | discover | |
| Cato Networks | — | gh:catonetworks | |
| Thales / Imperva | — | discover | Tel Aviv |
| Semperis | — | discover | |
| Island | — | gh:island | Comeet page too |
| Claroty | — | discover | |
| Axonius | — | gh:axonius | |
| Transmit Security | — | gh:transmitsecurity | |
| Orca Security | — | gh:orcasecurity | |
| Torq | — | gh:torq | |
| Apiiro | — | gh:apiiro | |
| BigID | — | gh:bigid | |
| Legit Security | — | gh:legitsecurity |  |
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
| Akamai | — | discover | Tel Aviv; C++ roles on LinkedIn |
| Fiverr | — | discover | Tel Aviv |
| monday.com | https://jobs.ashbyhq.com/monday.com | ashby:monday.com | Tel Aviv |
| 1Password (Apono) | https://jobs.ashbyhq.com/1password | ashby:1password | Tel Aviv |
| Lemonade | https://jobs.ashbyhq.com/Lemonade | ashby:lemonade | Tel Aviv |
| Hello Heart | https://job-boards.greenhouse.io/helloheart | gh:helloheart | Tel Aviv |
| Axon (911 / Carbyne) | https://job-boards.greenhouse.io/axon | gh:axon | Tel Aviv |
| Nanit | — | gh:nanit | Ramat Gan |
| DriveNets | https://www.comeet.com/jobs/drivenets/72.006 | comeet | Tel Aviv |
| IRONSCALES | https://www.comeet.com/jobs/ironscales/1A.007 | comeet | Tel Aviv |
| Intensity Global | — | discover | Tel Aviv; seen on Drushim |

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
| NVIDIA (incl. Mellanox) | https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite | workday | Yokneam roles excluded (north) |
| Applied Materials | https://amat.wd1.myworkdayjobs.com/External | workday | Rehovot |
| Apple | — | discover | Herzliya |
| Intel | — | discover | central sites only |
| Mobileye | https://jobs.eu.lever.co/mobileye | lever-eu:mobileye | `api.eu.lever.co/v0/postings/mobileye`; Jerusalem excluded; Petah Tikva / Ramat Gan OK |
| Ceva | — | discover | Ra'anana |
| Parallel Wireless | — | discover | Kfar Saba |
| LiveU | — | discover | Kfar Saba |
| Cisco | — | discover | |
| Siemens EDA | — | discover | Airport City |
| Medtronic | — | discover | Kfar Saba |
| Amazon / AWS | https://www.amazon.jobs/en/ | feed | `https://www.amazon.jobs/en/search.json?normalized_country_code%5B%5D=ISR` |
| Microsoft | — | discover | |
| Google | — | discover | |

## Trading & quant

| Company | Careers URL | Method | Notes |
|---|---|---|---|
| Final | — | discover | Herzliya / Ramat HaSharon |
| WorldQuant | — | gh:worldquant | Ramat Gan |
