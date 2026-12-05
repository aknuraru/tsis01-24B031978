# Agent instructions

Instructions for any AI coding agent working in this repository.

## Scope

- A static personal website for student 24B031978 (KBTU, Information Systems, 3rd year) in **Kazakh, Russian and English**.
- Plain HTML, CSS and vanilla JavaScript in `src/`. No frameworks, build tools, npm packages, CDNs or web fonts.
- Hosted on InfinityFree (Apache, `.htaccess`), HTTPS only.
- Out of scope: authentication, forms, databases, analytics, photos.
- Never invent facts about the student. Use only facts already in `src/assets/js/content.js` or `docs/02_content_privacy.md`. If a detail is unknown, leave it out and ask.

## Commands

```bash
python3 -m http.server 8765 --directory src          # run locally
python3 tools/run_tests.py http://localhost:8765      # run all automated tests (must be 100% PASS)
python3 tools/sync_fallback.py                        # after editing content.js
python3 tools/make_tests_csv.py                       # after a test run
python3 tools/build_submission.py                     # rebuild submission PDFs after docs change
node tools/build_presentation.js                      # rebuild the presentation
npx eslint src/assets/js                              # optional JS lint
```

## Conventions

- **Text:** every visible string goes into `content.js` under the same key for `kk`, `ru` and `en`. In HTML, reference it with `data-i18n="key"`, or `data-i18n-attr="attr:key"` for attributes. Keep the English text in the HTML as the no-JS fallback.
- **Insertion:** insert text with `textContent` only. Never use `innerHTML`.
- **Grader markers (do not rename or remove):**
  - `data-testid="lang-kk" | "lang-ru" | "lang-en"` on every page
  - `data-testid="menu"` on the mobile menu button
  - `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`
  - `<html lang>` must change to `kk`, `ru` or `en`
- **Russian text:** avoid gendered past-tense verbs about the author.
- **Kazakh text:** use the Kazakh letters ә ғ қ ң ө ұ ү һ і, not look-alike Latin or Russian letters.
- **External links:** `https://` only, `target="_blank" rel="noopener noreferrer"`, plus a visually-hidden "(opens in a new tab)" text.
- **Assets:** only local assets under `src/assets/`. No `http://` URLs. Every `<img>` has `alt`.
- **CSS:** use the custom properties in `:root`. Breakpoints are 1020 px, 860 px (mobile menu) and 560 px. Respect `prefers-reduced-motion`.
- **Commits:** small and meaningful, with a message that names the task, for example `T6: fix …`.
- **Secrets:** never commit secrets, FTP or hosting credentials, `.env` files, phone numbers, addresses, grades or documents.

## Acceptance criteria

A change is done only when:

1. `tools/run_tests.py` passes on all checks. The checks map to AC-01…AC-12 in `docs/requirements.csv` and the extra checks in `docs/tests.csv`.
2. There is no horizontal scrolling at 320 px and 375 px in all three languages.
3. Every new string exists in kk, ru and en, and a human has reviewed the translation.
4. `docs/` is updated when behaviour changes (design, tests, traceability).
5. The deployed HTTPS site has been checked after upload (`docs/06_deployment.md`).

Rules for this public repository:

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
