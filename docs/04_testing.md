# Testing, security and quality

The traceability table that maps every acceptance criterion AC-01…AC-12 to tests and results is [`tests.csv`](tests.csv). It is generated from the real test output (`evidence/tests/results.json`) by `tools/make_tests_csv.py`.

| AC | Tests |
| --- | --- |
| AC-01 | T-01 |
| AC-02 | T-02 |
| AC-03 | T-03 |
| AC-04 | T-04 |
| AC-05 | T-05 |
| AC-06 | T-06, T-17 |
| AC-07 | T-07 |
| AC-08 | T-08 |
| AC-09 | T-09 |
| AC-10 | T-10, T-22, T-23 |
| AC-11 | T-11 |
| AC-12 | T-12 |

Extra tests without an AC: T-13, T-14, T-16, T-18, T-19, T-20, T-21. Manual tests M-01…M-06 and deployed-site checks D-01…D-05 also map to AC-01, AC-02, AC-04, AC-05, AC-06 and AC-08.

## Automated checks

| Tool | What it checks | Result |
| --- | --- | --- |
| `tools/run_tests.py` (Playwright + Chromium 158) | 22 browser tests. They cover navigation, three-language switching, persistence, responsive layout at 375/320 px, the mobile menu, links and assets, a11y (alt text, accessible names, landmarks, unique ids, WCAG AA contrast), keyboard use, meta tags, error handling (storage blocked, JS disabled) and translation completeness | Run 1 (first output): 18/19 PASS. Run 2 (after review fixes, 22 tests): 21/22 PASS. The only FAIL, T-16, was the name placeholder in `<title>`. It was fixed by filling in my real name. Run 3 (local, 5 Dec): **22/22 PASS** (`evidence/tests/results.json`) |
| ESLint 10 (`eslint.config.mjs`) | JS errors: undefined variables, unused variables, `eval`, `==` | Run 1: 5 errors (intentional `catch (e)`), configured. Run 2: 0 |
| Agentic review (Claude sub-agent) | Requirements, security, accessibility, maintainability, translation | 14 findings (17 decision rows): 12 accepted, 2 corrected, 3 rejected (`05_ai_review.md`) |
| `grep` secret and privacy scan | Phone patterns, e-mails, `password`, `token`, `api_key`, FTP host in the whole repository and git history | No matches (see Security below) |

Browser compatibility: the automated tests run in Chromium, which covers Chrome, Edge, Opera and Yandex Browser. Only Chromium is installed in the test environment, so **Firefox and Safari (iOS) are tested manually** (see below). The code uses only widely supported features: ES5-style JavaScript with `URL`, `URLSearchParams`, `IntersectionObserver` (and a fallback when it is missing), CSS Grid, `clamp()` and custom properties.

## Manual user testing

Protocol: a person who has not seen the site gets these tasks on their own phone and on a laptop. I watch without helping and write down where they hesitate. Every task is a row M-01…M-06 that will be appended to `tests.csv` with their real result.

| Task | What it covers |
| --- | --- |
| M-01 | "Switch the site to Kazakh, then to Russian." (language switching, AC-01/02) |
| M-02 | "Find where I studied before university." (navigation, AC-04) |
| M-03 | "On your phone, open the menu and go to Projects." (mobile, AC-06) |
| M-04 | "How can you contact me?" (contact, AC-08) |
| M-05 | "Open the site in Firefox or Safari and switch language." (browser compatibility) |
| M-06 | "Was anything confusing, wrong or badly translated?" (open feedback) |

- **Tester:** Dana, a friend (first name only, with permission).
- **Date:** 5 December 2026.
- **Device and browser:** iPhone, Safari (iOS), on the public site https://24b031978.freedev.app.
- **Results:** all six tasks completed without help (M-01…M-06 in `tests.csv`, all PASS).
- **Feedback:** everything works well, and she found no typos or translation mistakes.
- **Defects found:** none.
- **Not covered:** Firefox was not tested. Safari (iOS) and Chromium (automated) were.

The source file for these rows is `evidence/manual/manual_tests.csv`.

## Defects and corrections

| Defect | Found by | Fix | Verified by |
| --- | --- | --- | --- |
| D-01 Skip link on privacy/404 left the page | Agentic review R-01 | `href="#main"` | T-09 (all pages) |
| D-02 Menu label English on kk/ru load | Review R-02 | `data-i18n-attr` on the button | T-22 |
| D-03 Russian school sentence in present tense | Review R-03 | Rewritten | T-13 + my reading |
| D-04 Inconsistent nav term across languages | Review R-04 | Same term in all 3 | T-13 |
| D-05 HSTS never sent behind the proxy | Review R-05 | `SetEnvIf X-Forwarded-Proto` | Response headers on the live site |
| D-06 Privacy statement over-claimed | Review R-08 | Reworded in 3 languages | T-21 + my reading |
| D-07 404 used the privacy description | Review R-11 | New key | T-22 |
| D-08 HTML fallback drifted from content | Review R-12 | `sync_fallback.py` | T-21 |
| D-09 Name placeholder in titles | Automated T-16 | Real name filled in | T-16 |
| D-10 Five ESLint errors on unused `catch` parameters | ESLint | Config `caughtErrors: none` | ESLint run 2 |

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Area | Measures | How verified |
| --- | --- | --- |
| HTTPS | InfinityFree free SSL certificate. `.htaccess` forces a 301 redirect to https (checks both `HTTPS` and `X-Forwarded-Proto`). HSTS header. No `http://` URLs in the source | T-14 (no http:// in source). Live site: padlock and http→https redirect (`06_deployment.md`) |
| Content-Security-Policy | `default-src 'self'`, no inline scripts or styles, `object-src 'none'`, `form-action 'none'`, `frame-ancestors 'none'` (HTTP header) plus a `<meta>` fallback | T-16. T-14 (no console CSP errors) |
| Other headers | `X-Content-Type-Options`, `X-Frame-Options DENY`, `Referrer-Policy`, `Permissions-Policy`, `Options -Indexes`, dotfiles denied | Live response headers |
| Input validation | The only input is `?lang=`. It is accepted only if it is in `["kk","ru","en"]`, otherwise the default is used. All text is inserted with `textContent`, never `innerHTML`, so there is no XSS path. There are no forms | Code review. T-01…T-03 |
| External links | `target="_blank"` always with `rel="noopener noreferrer"` | T-05 |
| Secrets | No secrets exist (static site). `.gitignore` blocks `.env`, FTP/SFTP configs and keys. FTP credentials are typed into the client only, never saved in the repository | `git log -p \| grep -iE "password\|passwd\|token\|api[_-]?key\|ftpupload"` returned nothing. The phone regex in T-08 also ran over every page |
| Authentication | Not implemented (`has_auth: false`). There is no private content, so a cosmetic login would add risk and earn no credit | — |
| Graceful failure | No JS: English content is readable (T-20). Storage blocked: the site still works (T-18). Unknown `?lang=`: falls back to the default. Missing page: custom 404 in the visitor's language. Missing `IntersectionObserver`: content shown without animation | T-18, T-20, T-02 (404) |
| Backup | Source in the public GitHub repository plus a local clone. Release tag `v1.0`. The hosted copy can be rebuilt from `src/` at any time | `06_deployment.md` |
