# Simulated cohort: 50 people, 10 teams, 7 skill areas

Synthetic people (names are invented) who took the assessment **in Shiny mode**: the real front-end in Chromium, and every message replayed through the real R server code (`qs_handle()`), so `server-results/` is exactly what the app writes on a server. All scores are on the 0-10 scale (levels are two-point bands: Novice 0-2, Developing 2-4, Proficient 4-6, Advanced 6-8, Expert 8-10). Regenerate with `dev/simulate/` (see the package README).

| | |
|---|---|
| People | 50 in 10 teams |
| Finished assessments | 47 (all verified by the server: True) |
| Still in progress (abandoned) | 3 (resumable with their code, see `admin-exports/sessions.csv`) |
| Graded answers | 2165, of which 297 multi-step scenarios |
| Disconnects / reconnections / device switches | 12 / 7 / 4 |
| PDF reports | 47 individual (`reports/<team>/`), 11 team (`team-reports/`) |
| Measurement check | true vs measured score: r = 0.74, mean abs. error 1.16 points, 83% within 2 points, true score inside the reported range 95% |
| Problem-solving score | 47 people, mean 4.5 / 10 (range 1.2-8.1) |

## By team

| Team | Finished | Self-rating | Measured | Gap (self - measured) | Overrated by 1+ point | Problem solving |
|---|---|---|---|---|---|---|
| Data Engineering | 5 | 5.5 | 4.6 | +0.9 | 47% | 4.1 |
| Data Governance | 5 | 6.6 | 4.9 | +1.7 | 65% | 4.9 |
| Data Science | 4 | 7.4 | 4.7 | +2.7 | 76% | 3.9 |
| Graduate Programme | 5 | 5.7 | 3.1 | +2.6 | 76% | 3.0 |
| Platform & DevOps | 5 | 7.0 | 4.9 | +2.0 | 63% | 5.5 |
| QC & Validation | 5 | 4.9 | 5.0 | -0.1 | 38% | 4.7 |
| Quantitative Analytics | 5 | 5.3 | 4.9 | +0.4 | 39% | 5.4 |
| Remote Delivery Hub | 4 | 4.8 | 4.2 | +0.6 | 43% | 3.3 |
| Shiny Apps | 5 | 6.5 | 5.3 | +1.2 | 64% | 5.4 |
| Statistical Programming | 4 | 6.7 | 4.4 | +2.2 | 78% | 4.1 |

## By area

| Area | People | Measured (mean) | Self-rating (mean) | Gap |
|---|---|---|---|---|
| R Programming | 47 | 4.9 | 5.9 | +1.1 |
| SAS Programming | 38 | 4.3 | 5.9 | +1.5 |
| Git & Version Control | 39 | 5.0 | 6.4 | +1.4 |
| Shiny | 42 | 3.7 | 5.1 | +1.4 |
| Software Engineering | 36 | 5.0 | 6.5 | +1.5 |
| Internal Tools & Platform | 40 | 4.4 | 6.2 | +1.8 |
| Async Collaboration | 47 | 4.9 | 6.2 | +1.3 |

## By behaviour (persona)

| Persona | People | Mean gap | Calibration labels |
|---|---|---|---|
| calibrated | 14 | +0.6 | Well calibrated 12, Overconfident 2 |
| honest | 7 | +0.8 | Well calibrated 4, Overconfident 3 |
| overconfident | 12 | +3.5 | Overconfident 12 |
| speedrunner | 7 | +2.8 | Well calibrated 5, Overconfident 2 |
| underconfident | 7 | -1.5 | Underconfident 5, Well calibrated 2 |

## Connection events

| Person | Event | Outcome |
|---|---|---|
| Carmen Vogel | reload after 9 answers | finished, 56/56 answers, 2 connections, verified: TRUE |
| Esther Kowalski | blip after 14 answers | finished, 35/35 answers, 2 connections, verified: TRUE |
| Farah Jovanovic | abandon after 5 answers | in_progress, 5/56 answers, 1 connections, verified: NA |
| Greta Yilmaz | switch after 11 answers | finished, 32/32 answers, 2 connections, verified: TRUE |
| Hugo Ferreira | reload after 8 answers | finished, 48/48 answers, 2 connections, verified: TRUE |
| Jia Nakamura | reload after 9 answers | finished, 40/40 answers, 2 connections, verified: TRUE |
| Mateo Iyer | reload after 10 answers | finished, 48/48 answers, 2 connections, verified: TRUE |
| Priya Fischer | reload after 9 answers | finished, 48/48 answers, 2 connections, verified: TRUE |
| Sven Abe | abandon after 8 answers | in_progress, 8/84 answers, 1 connections, verified: NA |
| Tara Hoffmann | switch stale after 11 answers | finished, 56/56 answers, 2 connections, verified: TRUE |
| Tomas Ivanova | switch after 14 answers | finished, 56/56 answers, 2 connections, verified: TRUE |
| Umar Olsen | abandon after 5 answers | in_progress, 5/56 answers, 1 connections, verified: NA |
| Wei Eriksen | blip after 10 answers | finished, 56/56 answers, 2 connections, verified: TRUE |
| Yara Santos | switch after 4 answers | finished, 32/32 answers, 2 connections, verified: TRUE |

Events: *reload* = page closed and reopened (new Shiny session, same browser); *switch* = continued on another device with the resume code; *switch stale* = the last checkpoint never reached the server before switching (the answer is recovered from the server's log); *blip* = network drop and reconnection; *abandon* = never came back.

## Folder contents

- `server-results/`: the app's results folder as written on the server (sessions, completed results, PDFs, responses.csv, audit.log)
- `admin-exports/`: what `qs_results()` (long and wide), `qs_sessions()`, `qs_responses()` and `qs_audit()` return, as CSV
- `qs_archive("examples/simulated-cohort/server-results")`: generates a `.tar.gz` bundle (also downloadable by admins from the Team page)
- `reports/<team>/`: the PDF each person downloaded; `team-reports/`: team PDFs from the Team page
- `profiles.csv`: ground truth of the simulation (true 0-10 score per area, persona, self-ratings, events, measured scores)
