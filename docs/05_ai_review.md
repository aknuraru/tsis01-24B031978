# AI workflow and agentic review

## Tools and models

| Tool | Model | Used for |
| --- | --- | --- |
| Claude (claude.ai, agent mode with file, shell and browser-test tools) | Claude Opus 5.5 | Planning, implementation, tests, debugging, refactoring |
| Claude review sub-agent (separate agent, started fresh, did not see the code being written) | Claude Opus 5.5 | Independent code review against requirements |
| Playwright (Chromium), ESLint 10 | — (not AI) | Automated verification of AI output |

All AI exchanges are in `ai/exchange-*.md` and in `submission/03_AI_Evidence.pdf`.

## Context given to the agent

I did not use vague prompts. Each agent got the context it needed:

- **Requirements:** the assignment slides and the submission guide (PDF), then `docs/requirements.csv` with stable IDs FR/NFR/US/AC.
- **Repository map:** the template structure. The review agent was given the full file list and the role of each file.
- **Constraints:** InfinityFree (Apache, HTTPS behind a proxy), no external libraries, the grader markers (`data-testid`, `data-section`, `<html lang>`), a public repository with no private data, and "do not invent facts".
- **Relevant files:** the reviewer was told exactly which files to read (`src/**`, `requirements.csv`, `03_design.md`) and to verify each finding in the code.
- **Output format:** ID, file and line, problem, fix and severity, so that every finding could be checked and traced.

The exact review prompt and the complete response are in [`../ai/exchange-03.md`](../ai/exchange-03.md).

## How I verified the findings

For each finding I opened the file and line it named and checked the claim. Where possible, I wrote or extended an automated test that fails on the old code and passes on the fixed code:

- **Test-backed findings:** R-01 → T-09 (extended to all pages); R-02 and R-11 → T-22; R-10 → T-23; R-12 → T-21.
- **Findings that need the live host:** R-05 and R-06 cannot be tested locally (there is no Apache here). They are checked on the hosted site with browser DevTools → Network → Response headers (see `06_deployment.md`).

## Review findings

Totals: **12 accepted, 2 corrected, 3 rejected.** R-07, R-12 and R-14 had several parts, so they are split into separate rows where my decision differed between parts.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Skip link on `privacy.html`/`404.html` pointed to `index.html#main` (left the page). Use `#main` | accepted | Verified with `grep`: it really navigated to the home page, which breaks AC-09 "any page". Old T-09 only tested the home page | `387ad87`, `src/privacy.html`, `src/404.html`; T-09 extended to 3 pages: PASS |
| R-02 | Menu button `aria-label` stays English on kk/ru load (deferred-script race) | accepted | Verified: `i18n.js` fires `languagechange` before `main.js` adds its listener. Fixed with `data-i18n-attr` on the button | `387ad87`, `src/index.html`; T-22 PASS ("Мәзірді ашу") |
| R-03 | Russian "Школа, в которой я учусь…" is present tense for a past school | accepted | Real grammar error from the first output. Replaced with gender-neutral «Моя школа до поступления в университет.» | `387ad87`, `content.js`; T-13 PASS |
| R-04 | Nav label "Activities" (en) and "Достижения"/"Жетістіктер" (ru/kk) differ. Use the long section title "Achievements & hobbies" in nav; ru «Пешие походы», kk «Жаяу саяхат» | corrected | I agreed the terms must match (NFR-07), but a long nav label would not fit 7 items on desktop. I used the short term **"Achievements" / «Достижения» / «Жетістіктер»** in all three. It matches the first word of the section title. Accepted the hiking wording | `387ad87`, `content.js`; T-13, T-07 PASS |
| R-05 | HSTS uses `env=HTTPS`, which is never set behind the InfinityFree proxy | accepted | Correct: TLS ends at the proxy (the redirect rule already relies on `X-Forwarded-Proto`). Added `SetEnvIf X-Forwarded-Proto` → `IS_HTTPS` | `387ad87`, `src/.htaccess`; checked on the live host (06_deployment) |
| R-06 | CSP only in `<meta>`; send it as an HTTP header with `frame-ancestors` | accepted | Meta CSP cannot set `frame-ancestors`. The header is added in `.htaccess`. Meta kept as a fallback if `mod_headers` is off | `387ad87`, `src/.htaccess`; T-16 checks meta CSP |
| R-07a | Two "Open on GitHub" links go to the profile, not to a project repository | corrected | The reviewer suggested linking each repository. I do not have public repository URLs for those two projects, so I **relabelled** the links "My GitHub profile" instead of claiming a repository | `387ad87`, `index.html`, `content.js`; T-05, T-23 PASS |
| R-07b | Movie Tracker features and the data pipeline "are not backed by anything" and may be invented | rejected | The reviewer did not have my facts. The features (watchlist, review, star, filter) and the pipeline project come word for word from my own message (`docs/evidence/initial-prompt.md`, message 2). The AI deliberately did **not** add a stack or olympiad level that I had not given | `docs/evidence/initial-prompt.md`; `02_content_privacy.md` (false-claims control) |
| R-08 | Privacy statement over-claims "no cookies" (InfinityFree's bot check sets a cookie) and "never leaves your device" (`?lang=` is in the URL) | accepted | Both are true. A privacy statement must be accurate. Reworded in all three languages | `387ad87`, `content.js` (`privacy.short`, `pp.s1.t`, `pp.s2.t`); T-21 PASS |
| R-09 | Kazakh grammar: «хоббилерімнің», «байланысу ыңғайлы», consistent possessives | accepted | I checked each change; the corrected forms are standard Kazakh | `387ad87`, `content.js` (kk) |
| R-10 | Identical "Open on GitHub" link names; language buttons fail label-in-name; `aria-current="location"` | accepted | Added `aria-describedby` to each project title. Changed button labels to "KK — Қазақша" so they contain the visible text. Use `aria-current="location"` | `387ad87`; T-23 PASS, T-10 PASS |
| R-11 | 404 page used the privacy page's meta description; its "Back to home" link missed `data-keep-lang` | accepted | Verified in `404.html`. Added a `meta.notFoundDescription` key in kk/ru/en | `387ad87`; T-22 PASS |
| R-12a | Copy the shared header/footer into one place (avoid duplication) | rejected | With no build step and no PHP, sharing the header would need JavaScript injection. That would break the no-JS fallback (T-20), flash content on load and put the grader's `data-testid` buttons behind JavaScript. Three small static pages are acceptable. The risk is controlled by tests instead (T-02, T-09 run on all pages) | `03_design.md` DD-02; T-20 PASS |
| R-12b | HTML fallback text has drifted from `content.js` (meta description) | accepted | Verified. Added `tools/sync_fallback.py` and test T-21, which fails on any drift | `387ad87`, `f5aef22`; T-21 PASS |
| R-13 | Design doc does not match code (breakpoint 760 vs 860 px, `main.js` duties, page weight claim) | accepted | Verified each item. Measured weight is 73,746 bytes, not "< 60 KB" | `b48295e`, `docs/03_design.md` |
| R-14a | `.js .reveal {opacity:0}` hides content until scrolled; show by default | rejected | Content is visible with no JS (T-20), with reduced motion (`prefers-reduced-motion`) and in print. The a11y/contrast test runs with reduced motion, so it checks visible text (T-10). The fade-in is an encouraged enhancement | `style.css` reduced-motion block; T-10, T-20 PASS |
| R-14b | Use a function replacer for `{name}`; rewrite `data-keep-lang` links on render, not on click | accepted | A name with `$&` would break `String.replace`. Middle-click lost the language | `387ad87`, `src/assets/js/i18n.js`; T-11 PASS |

## Other AI-assisted checks

- **ESLint:** the first run (`docs/evidence/lint/eslint-run1.txt`) reported 5 `no-unused-vars` errors, all on intentionally ignored `catch (e)` parameters. I configured `caughtErrors: "none"` rather than removing the parameters, so the code stays valid for older browsers that do not support optional catch binding. The second run is clean.
