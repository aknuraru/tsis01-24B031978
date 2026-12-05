# TSIS #01 personal website

A personal website in Kazakh, Russian and English, built through a documented vibe-coding workflow for the KBTU Software Engineering course.

## Student

- Student ID: 24B031978
- Name: Ryskul Aknur
- Group: Tue, 16 - 19
- Programme: Information Systems, 3rd year, KBTU

## Links

- Website (HTTPS): https://24b031978.freedev.app
- Repository: https://github.com/aknuraru/tsis01-24B031978
- Release: tag `v1.0`
- Vibe-coding platform: Claude (claude.ai), model Claude Opus 5.5

## Scope

In scope: a static site with eight content blocks (intro, education, subjects, activities, projects, plans, contact, privacy), a full privacy page and a 404 page. It has full kk/ru/en translations, a responsive layout with a mobile menu, keyboard accessibility and an HTTPS-only deployment to InfinityFree.

Out of scope: login, contact form, database, analytics, photos. See `docs/01_requirements.md`.

## How to run

No build step. Any static server works:

```bash
python3 -m http.server 8765 --directory src
# open http://localhost:8765/?lang=kk
```

Run the automated tests (Python 3 and Playwright with Chromium):

```bash
pip install playwright && python3 -m playwright install chromium
python3 -m http.server 8765 --directory src &
python3 tools/run_tests.py http://localhost:8765          # local
python3 tools/run_tests.py https://24b031978.freedev.app           # deployed site
```

Results go to `docs/evidence/tests/results.json` with screenshots alongside.

Deploy: upload **the contents of** `src/` (including the hidden `.htaccess`) into `htdocs/` with the InfinityFree File Manager or FTP. See `docs/06_deployment.md`.

## Repository map

```
README.md            this file
AGENTS.md            instructions for AI coding agents
LICENSES.md          sources and licenses of all assets
submission.json      machine-readable submission data
src/                 website, exactly as uploaded to htdocs/
  index.html, privacy.html, 404.html, .htaccess, robots.txt
  assets/css/style.css
  assets/js/content.js   all kk/ru/en text
  assets/js/i18n.js      language switching
  assets/js/main.js      menu, animations
  assets/img/            favicon.svg, topo.svg (original)
tools/run_tests.py           automated browser tests
tools/make_tests_csv.py      writes docs/tests.csv from test results
tools/sync_fallback.py       copies English text into the HTML no-JS fallback
tools/build_submission.py    builds submission/01_Report.pdf and 03_AI_Evidence.pdf
tools/build_presentation.js  builds submission/05_presentation.pptx
docs/                requirements, design, tests, review, deployment, reflection
  requirements.csv, tests.csv
  diagrams/          Mermaid sources (.mmd), wireframes (.svg), renders (.png)
  evidence/          initial prompt, first output, test screenshots
ai/                  exchange-01.md … exchange-06.md (AI exchanges)
submission/          01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
