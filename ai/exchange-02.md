---
id: 2
date: 2026-12-05
tool: Claude (claude.ai, agent mode with file, shell and headless-browser tools)
model: Claude Opus 5.5
stage: implementation
---
## Prompt summary

I answered the AI's planning questions with my real facts: student ID and group, major and year, previous school, subjects, hobbies, achievement, projects, career plan and GitHub. The AI then generated the first version of the site and the documentation.

## Exact prompt

```
1) 24B031978, Tue 16-19; 2) Information Systems, 3 year, name:172 lyceum Almaty;3) Discrete Structures [everything related to math], web development [learned Django and angular], fundamental of business for information systems[about business field], devops[about deployment];4)) my hobbies is swimming and hiking , main achievement physics olympiad and I took 2 nd place , 5) 1) Kbtu movie-tracker [to add films to watchlist, review, star,filter], end to end data engineering pipeline;6) my career plan maybe to become an good it specialist and work in worldwide companies , 7) my GitHub: https://github.com/aknuraru; 8) ;
```

## Complete response

The response was a long agent run, not a single text reply. The visible text and every artifact it produced are recorded here. All artifacts are in the repository with their commits.

First visible message:

> Thanks, that's enough to start. Two things are still missing: your **full name** (I'll put in a placeholder that one command replaces) and your **InfinityFree subdomain** (same). I'm building now.

Actions and outputs, in order (commit in brackets):

1. Initialised the repository from the template (`63116d2`).
2. Wrote `docs/requirements.csv`: FR-01…FR-10, NFR-01…NFR-08, US-01…US-09, AC-01…AC-12, 2 iterations. Wrote `docs/01_requirements.md`: audience, goals, scope, constraints, risks, exclusions, backlog (`cc3e996`).
3. Wrote `docs/02_content_privacy.md`: content inventory, public/private/omitted classification, risk assessment (`a8fa534`).
4. Wrote the Mermaid diagrams (sitemap, sequence, component/class, use-case) and the SVG wireframes for desktop and mobile, rendered them to PNG, and wrote `docs/03_design.md` (`344bbc2`).
5. Generated the website: `index.html`, `privacy.html`, `404.html`, `assets/css/style.css`, `assets/js/content.js` (kk/ru/en), `i18n.js`, `main.js`, the original `topo.svg` and `favicon.svg`, `.htaccess` and `robots.txt`. Screenshots were taken and the first output was saved to `docs/evidence/first-output/` (`41393b5`). First visible note after the screenshots:
   > The first version renders cleanly. The overflow you can see is only from the name placeholder. I'll save this as the "first usable output" evidence and commit it, then run tests.
6. Wrote `tools/run_tests.py` (19 Playwright checks) and ran it: 18/19 PASS, with T-16 failing because of the name placeholder (`65aa9b0`). Visible note:
   > 18 of 19 tests pass. The one failure is the placeholder name in page titles, which is a real defect that your name will fix. Next, the assignment requires an **AI agent code review**, so I'm handing the code to a separate reviewer agent that hasn't seen it being written.
7. Started the independent review agent (exchange 03), then applied the fixes and extended the tests: 21/22 PASS (`387ad87`, `f5aef22`, `b48295e`).
8. Wrote README, AGENTS, LICENSES, the deployment and checkpoint templates, the testing doc, the review doc, the reflection draft, `submission.json`, `02_Source.txt`, `04_Demo.txt`, and the build scripts for the PDFs and the presentation.

## Output used

- The whole first version of the site and docs. I kept the structure and the design ("trail map" theme, topographic lines, monogram instead of a photo).
- The kk/ru translations as a draft that I reviewed.

## Problems found

- The full name and subdomain were missing, so placeholders `__FULL_NAME__` and `__SITE_HOST__` were used. Test T-16 caught the placeholder in `<title>`.
- The Russian school sentence was in the wrong tense («учусь»). This was found later by the review (R-03).
- The privacy statement over-claimed "no cookies" (R-08).
- The design doc said the breakpoint was 760 px while the code used 860 px (R-13).

## Changes made

All changes are listed with commits in `docs/05_ai_review.md`. Afterwards, I replaced the placeholders with my real name and subdomain.

## Verification sources

- `tools/run_tests.py` results: `docs/evidence/tests/run1/results.json` and `docs/evidence/tests/run2/results.json`
- ESLint: `docs/evidence/lint/`
- My own reading of every sentence against the facts in my prompt above.
