# Supervision checkpoints

Only real checkpoints are recorded here. None of the teacher supervision checkpoints took place before submission. The project was planned, built, tested and deployed in one working session on 5 December 2026, so I had no work-in-progress meeting with the teacher. Nothing below is invented.

| # | Checkpoint | Status | Date | Teacher feedback | Changes made |
| --- | --- | --- | --- | --- | --- |
| 01 | Requirements approval (scope, public/private content, stories, criteria, backlog) | Not held | — | — | — |
| 02 | Design approval (sitemap, wireframes, UML, architecture, multilingual plan) | Not held | — | — | — |
| 03 | Prototype review (first deployed or local version, repository structure, risks) | Not held | — | — | — |
| 04 | Quality review (traceability, tests, defects, agentic review, corrections) | Not held | — | — | — |
| 05 | Launch review (public URL, final evidence, reflection, short demonstration) | Pending: takes place after submission | — | — | — |

## What replaced the missing teacher feedback

Without checkpoints, I used other feedback loops. They are recorded with evidence but do **not** count as teacher checkpoints:

- **Instead of requirements and design approval:** the requirements and design were written before any code. They are checked against the assignment slides and the submission guide (`01_requirements.md`, `03_design.md`).
- **Instead of a prototype review:** the first AI output was saved and tested automatically (run 1: 18/19 PASS, `evidence/tests/run1/`).
- **Instead of a quality review:** an independent AI review agent produced 14 findings, which led to 17 decisions (`05_ai_review.md`). A manual test with another person found no defects (`04_testing.md`).
- **Instead of a launch review:** deployed-site checks D-01…D-05 (`06_deployment.md`).

## Launch review (to be completed at the demonstration)

- Presented: public HTTPS URL https://24b031978.freedev.app, tag `v1.0`, deployment evidence, reflection, live demo of language switching on desktop and phone.
- Teacher feedback and any changes will be recorded after the demonstration if a new release is allowed.
