---
id: 3
date: 2026-12-05
tool: Claude (claude.ai, agent mode) — separate review sub-agent started by the main agent
model: Claude Opus 5.5
stage: review
---
## Prompt summary

I asked an independent agent to review the code against the requirements, security, accessibility, maintainability and translation quality. The agent had not seen the code being written. I gave it the repository map, the constraints, the files to read and an output format. It was told not to edit files.

## Exact prompt

```
You are a code reviewer. Review a small static personal website against its requirements, security, accessibility and maintainability. Do NOT edit any files — only read and report.

## Repository map
/home/claude/tsis01-24B031978/
- src/index.html, src/privacy.html, src/404.html — pages
- src/assets/css/style.css — all styles
- src/assets/js/content.js — all kk/ru/en text (window.CONTENT), PROFILE (name is a placeholder __FULL_NAME__ on purpose — ignore that, it will be filled in)
- src/assets/js/i18n.js — language switching
- src/assets/js/main.js — mobile menu, reveal animation, active nav
- src/.htaccess — Apache config for InfinityFree hosting
- docs/requirements.csv — requirements FR-01..FR-10, NFR-01..NFR-08, user stories, acceptance criteria AC-01..AC-12
- docs/03_design.md — design document
- tools/run_tests.py — automated tests

## Constraints
- Hosting: InfinityFree free plan (Apache, .htaccess supported, no server-side build), served over HTTPS.
- No external libraries/fonts; plain HTML/CSS/JS.
- An automated grader requires: buttons data-testid="lang-kk|lang-ru|lang-en" on every main page, data-testid="menu" for the mobile menu button, <html lang> switching to kk/ru/en, data-section blocks intro, education, subjects, activities, projects, plans, contact, privacy; meta charset utf-8, viewport, meaningful title; alt on every image; no horizontal scroll at 375 px; HTTPS only, no http:// assets.
- Public repository: no secrets/private data (no phone, address, grades).
- Content must be truthful; flag anything that reads like an invented claim.
- Kazakh and Russian text: flag grammar/tense errors or inconsistent terminology between languages (e.g. nav labels vs section titles). Note: Russian text intentionally avoids gendered past-tense verbs because the author's gender is not stated.

## Task
Read every file under src/ plus docs/requirements.csv and docs/03_design.md. Report concrete findings, each with: ID (R-01, R-02...), file and line/selector, the problem, a suggested fix, and severity (high/medium/low). Cover: requirement coverage, security (.htaccess, CSP, link handling, XSS), accessibility, maintainability/duplication, translation quality, and mismatches between docs and code. Aim for 8–15 findings, most important first. Be specific and verify each finding by reading the code — do not guess. Final answer: the findings list only, in Markdown.
```

## Complete response

(The agent used 8 tool calls to read the files. Its final report, word for word:)

# Code review findings: tsis01-24B031978

I read every file under `src/` (HTML, `.htaccess`, `robots.txt`, CSS, all JS, SVGs), plus `docs/requirements.csv` and `docs/03_design.md`. No files were changed.

| ID | Severity | Area |
|---|---|---|
| R-01 | high | Accessibility / AC-09 |
| R-02 | medium | i18n bug / accessibility |
| R-03 | medium | Translation (ru tense) |
| R-04 | medium | Terminology consistency (NFR-07) |
| R-05 | medium | Security (.htaccess HSTS) |
| R-06 | medium | Security / NFR-04 (CSP) |
| R-07 | medium | Truthfulness / FR-06 |
| R-08 | medium | Privacy statement accuracy |
| R-09 | low | Translation (kk grammar) |
| R-10 | low | Accessibility (link purpose, label-in-name) |
| R-11 | low | Bug (404 meta) |
| R-12 | low | Maintainability / duplication |
| R-13 | low | Docs vs code mismatch |
| R-14 | low | Minor code quality |

---

### R-01 (high): The skip link on privacy.html and 404.html goes to a different page
- **Where:** `src/privacy.html:18` has `href="index.html#main"`. `src/404.html:18` has `href="/index.html#main"`.
- **Problem:** On these pages, "Skip to content" loads the home page instead of moving focus to this page's own `<main id="main">`. AC-09 says "Given **any** page… moves focus to the main content", so this fails it, and it confuses keyboard and screen-reader users. `tools/run_tests.py` T-09 only seems to test the home page, so the tests miss it.
- **Fix:** Use `href="#main"` on both pages, and extend T-09 to cover privacy.html and 404.html.

### R-02 (medium): The menu button's label stays English when the page loads in kk or ru
- **Where:** `src/assets/js/i18n.js:135` and `:97` (`render` dispatches `languagechange`), `src/assets/js/main.js:44-46`, and the menu button at `index.html:45` (also privacy/404).
- **Problem:** Both scripts are `defer`. When deferred scripts run, `document.readyState` is already `"interactive"`, so `i18n.js` calls `init()` straight away. It renders and fires `languagechange` before `main.js` has run and added its listener. The menu button has no `data-i18n-attr`, so its `aria-label` stays "Open menu" until the user first clicks it. Screen-reader users on kk/ru pages hear English.
- **Fix:** Add `data-i18n-attr="aria-label:menu.open"` to the menu button, or call `setOpen(false)` at the end of `initMenu()`. The `menu.label` key is never used, so remove it or use it.

### R-03 (medium): Russian school text uses the wrong tense
- **Where:** `content.js:142`, `"edu.school.text": "Школа, в которой я учусь до поступления в университет."`
- **Problem:** "учусь" is present tense ("I study"), but this is about a past school. It is grammatically wrong and contradicts the EN "studied" and KK "оқыған".
- **Fix:** Use a gender-neutral past form, e.g. «Школа, в которой прошла моя учёба до поступления в университет.» or «Школа, где я учи… » → better «Моя школа до поступления в университет.»

### R-04 (medium): Nav label for the activities section does not match its title, and differs between languages (NFR-07)
- **Where:** `content.js:31` and `:59` (en), `:125` and `:153` (ru), `:219` and `:247` (kk).
- **Problem:**
  - EN nav says "Activities" but the section title is "Achievements & hobbies".
  - RU and KK nav say only "Достижения" / "Жетістіктер" ("Achievements") and leave out hobbies.
  - So the three languages use different terms for the same link. NFR-07 requires the same terms in all three.
  - Also, RU "Хайкинг" (`:161`) is an anglicism, while the description says «пешие маршруты». «Пешие походы» is more natural. KK has the same issue: "Хайкинг" vs «жаяу серуендер».
- **Fix:** Use one term everywhere, e.g. nav "Achievements & hobbies" / «Достижения и увлечения» / «Жетістіктер мен хоббилер». If that is too long, use "Hobbies & awards" in all three. Change ru `act.hike.name` to «Пешие походы» and kk to «Жаяу саяхат».

### R-05 (medium): The HSTS header is never sent on InfinityFree
- **Where:** `src/.htaccess:27`, `Header always set Strict-Transport-Security "max-age=31536000" env=HTTPS`
- **Problem:** InfinityFree ends TLS at a proxy, which is why line 11 checks `X-Forwarded-Proto`. Apache therefore never sets the `HTTPS` environment variable, so this condition is always false and no HSTS header goes out. That weakens the "HTTPS only" requirement (NFR-04).
- **Fix:** Add `SetEnvIf X-Forwarded-Proto "^https$" IS_HTTPS` and use `env=IS_HTTPS`, or use `"expr=%{HTTP:X-Forwarded-Proto} == 'https'"`. Check the live response headers with `curl -I`. If mod_headers is not available on the free plan, record that in the docs rather than claiming the headers are sent.

### R-06 (medium): CSP is only a `<meta>` tag, not an HTTP header
- **Where:** `index.html:6`, `privacy.html:6`, `404.html:6`; `.htaccess` has no CSP header.
- **Problem:** NFR-04 says the site "sends a Content-Security-Policy". A meta CSP cannot set `frame-ancestors` and only takes effect once the HTML is parsed. The same policy string is also copied into three files.
- **Fix:** Add `Header always set Content-Security-Policy "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'none'"` to `.htaccess`. Keep the meta tag only as a fallback, or reword NFR-04 to say "declares".

### R-07 (medium): Project links and descriptions may overstate what exists
- **Where:** `index.html:167` and `:176` (both `href="https://github.com/aknuraru"`, the profile root), `content.js:70`, `:73`, `:76`.
- **Problem:**
  - The section lead says "Things I have built. The code is on my GitHub." Each card says "Open on GitHub", but two of the three go to the profile, not a repository. Visitors cannot check the specific project, which undermines FR-06 and AC-05 in spirit.
  - The Movie Tracker features (watchlist, reviews, star ratings, filters) and the "end-to-end data engineering pipeline" are not backed by anything in the requirements.
  - The pipeline description is generic text with no stack or data source. It reads like filler and could look invented.
  - The olympiad entry (`act.olymp.*`) gives no level or year. "Second place in a physics olympiad" is very vague.
- **Fix:** Link each card to its public repository, or label the link "GitHub profile". The author should confirm each listed feature and add real details (tech stack, data source, olympiad level and year), or cut the text down to what can be verified.

### R-08 (medium): The privacy statement says more than the site can guarantee
- **Where:** `content.js:88`, `:96`, `:98` (and the ru/kk versions).
- **Problem:**
  - "No cookies" and "Nothing [is collected]": InfinityFree's free plan normally runs a browser-verification step that sets a `__test` cookie before serving the site. Check this on the live URL.
  - "It never leaves your device" (about `site-lang`): `updateUrl` (`i18n.js:100-108`) and the `data-keep-lang` handler (`i18n.js:125-134`) put `?lang=xx` into URLs. Those URLs are sent to the server and appear in its logs and in shared links.
- **Fix:** Reword along these lines: "The site itself sets no cookies; the hosting provider may set a technical cookie for bot protection. Your language choice is stored in localStorage and also appears in the page address as ?lang=." Update all three languages.

### R-09 (low): Kazakh grammar and consistency
- **Where and problem:**
  - `content.js:254`, «Негізгі хоббиімнің бірі»: "one of my main hobbies" needs the plural, «Негізгі хоббилерімнің бірі».
  - `content.js:273`, «Менімен GitHub арқылы байланысқан ыңғайлы»: colloquial. More standard: «Менімен GitHub арқылы байланысу ыңғайлы.»
  - `content.js:288`: possessives are inconsistent («атымды, мамандығымды… пәндерді, хоббилерді… жобаларды») and change in the middle of the list.
- **Fix:** Apply the corrections above. Use the possessive consistently («пәндерімді, хоббилерімді, жобаларымды»).

### R-10 (low): Link text and accessible names
- **Where and problem:**
  - `index.html:167-188`: three identical "Open on GitHub" links. In a screen reader's links list they cannot be told apart (WCAG 2.4.4/2.4.9).
  - `index.html:41-43` (and other pages): the visible text is "KK/RU/EN" but `aria-label` is "Қазақша/Русский/English". The accessible name does not contain the visible text, which fails WCAG 2.5.3 (label in name), so voice-control users cannot say "click KK".
  - `main.js:78`: `aria-current="true"` for an in-page section link. `aria-current="location"` is the correct value.
- **Fix:**
  - Add `aria-describedby` pointing to each card's `<h3>` (give the h3s ids), or add the project name inside the visually-hidden span.
  - Remove the `aria-label` from the language buttons and use `title` plus a visually-hidden full name, or make the label "KK – Қазақша".
  - Use `aria-current="location"` and update the selector at `style.css:125`.

### R-11 (low): 404 page uses the privacy page's description
- **Where:** `src/404.html:2`, `data-desc-key="meta.privacyDescription"`
- **Problem:** After JavaScript runs, the 404 page's meta description becomes the privacy statement description. There is no `meta.notFoundDescription` key.
- **Fix:** Add `meta.notFoundDescription` in all three languages and reference it. Also, `404.html:153` "Back to home" (`href="/"`) has no `data-keep-lang`, unlike the other home links.

### R-12 (low): Duplicated markup and text that has already drifted
- **Where:**
  - The header, nav, language switch and footer are copied into all three HTML files. 404.html uses root-absolute paths while the others use relative paths.
  - The English fallback text is written in the HTML and again in `content.js`, and it has already diverged. `index.html:9` meta description is "Personal website: third-year…" but `content.js:18` is "Personal website of {name}: third-year…".
  - The CSP and referrer meta tags are repeated in every page.
- **Problem:** It is easy to forget one copy, which works against NFR-06's goal of a single source of text.
- **Fix:** Add a test to `tools/run_tests.py` that checks every `data-i18n` key exists in all three languages and that the HTML fallback text equals `CONTENT.en`. Keep the shared header/footer identical, or document that it is a deliberate copy. Move the CSP to `.htaccess` (see R-06).

### R-13 (low): Design document does not match the code
- **Where and problem:**
  - `docs/03_design.md:46-47` says the menu breakpoint is 760 px. `style.css:314` uses `max-width: 860px`. (760 px is actually `.narrow`.)
  - `03_design.md:79` describes main.js as "mobile menu, scroll reveal, footer year". It also fills profile fields and highlights the active nav link.
  - The directory tree at `03_design.md:75` leaves out `assets/img/topo.svg`.
  - `03_design.md:97` says `data-i18n-attr` translates `alt` and `content`. Only `aria-label` is used.
  - `03_design.md:122` says "< 60 KB total". The home page plus CSS, JS and images comes to about 72 KB. That is still under NFR-05's 150 KB, but the claim is wrong.
- **Fix:** Update the design document to match the code: 860 px breakpoint, full description of main.js, topo.svg in the tree, the real attributes, and "≈ 72 KB".

### R-14 (low): Smaller code-quality points
- **Where and problem:**
  - `style.css:299`: `.js .reveal { opacity: 0 }` hides all section content until IntersectionObserver fires. Automated contrast/a11y checks (AC-10) and screenshots taken without scrolling can see invisible text.
  - `i18n.js:57`: `value.replace(/\{name\}/g, PROFILE.name)`. A name containing `$&` or `$'` would be mangled. Use a function replacer, `function () { return PROFILE.name; }`.
  - `i18n.js:125-134`: the language is only added to `data-keep-lang` links on `click`, so middle-click or "open in new tab" loses `?lang=`. This only matters if storage is blocked.
- **Fix:** Show content by default and only hide it once the observer is ready (or make sure the test harness scrolls). Use the function replacer. Rewrite the `data-keep-lang` hrefs inside `render()` instead of on click.

Things I checked and found nothing to report:
- **Grader hooks:** the `data-testid`s, `data-section` ids, charset/viewport meta, the `<html lang>` switching, and the absence of `http://` assets and `<img>` elements.
- **Layout and XSS:** I found no horizontal-scroll risk at 375 px from reading the CSS. The i18n code uses `textContent` and only accepts `?lang=` values from a fixed list.

## Output used

All 14 findings were checked against the code. Three of them had parts with different decisions, giving 17 decision rows: 12 accepted, 2 corrected, 3 rejected. Full table: `docs/05_ai_review.md`.

## Problems found

- R-07b was wrong: the reviewer did not have my facts. The project features come from my own message (`docs/evidence/initial-prompt.md`). Rejected.
- R-04's suggested long nav label would not fit 7 items on desktop. I used the same short term in all three languages instead (corrected).
- R-12a (move the shared header into one file) would need JavaScript injection on a static host and would break the no-JS fallback. Rejected.
- R-14a (reveal animation hides text) does not apply to the no-JS, reduced-motion or print paths. Rejected.

## Changes made

- Commit `387ad87`: fixes for R-01, R-02, R-03, R-04 (corrected), R-05, R-06, R-07a (corrected), R-08, R-09, R-10, R-11, R-12b, R-14b.
- Commit `f5aef22`: new and extended tests T-09 (all pages), T-21, T-22 and T-23 that fail on the old code.
- Commit `b48295e`: design document aligned with the code (R-13).

## Verification sources

- Code inspection of each cited file and line before deciding.
- `tools/run_tests.py`, run 2: 21/22 PASS. The only FAIL was the name placeholder (`docs/evidence/tests/run2/results.json`).
- WCAG 2.2: 2.4.1 Bypass Blocks, 2.4.4 Link Purpose, 2.5.3 Label in Name.
- Apache `mod_setenvif` / `mod_headers` documentation (for `SetEnvIf X-Forwarded-Proto`).
