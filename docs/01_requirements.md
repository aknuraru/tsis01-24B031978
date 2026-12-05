# Requirements baseline

The full list of requirements, user stories and acceptance criteria, with stable IDs, is in [`requirements.csv`](requirements.csv). This file explains the context around them.

## Target audience

| Audience | What they want from the site |
| --- | --- |
| Teacher and course graders | Check that every required section exists, in three languages, and that the engineering evidence matches the site |
| Classmates and KBTU community | Learn who I am, what I study and what I have built |
| Recruiters and internship mentors | Quickly see my major, my skills, my projects and how to contact me |
| Kazakh-, Russian- and English-speaking visitors | Read the site in the language they are most comfortable with |

## User goals

1. Understand who I am in under 30 seconds (intro and education first).
2. Read the site in Kazakh, Russian or English and switch at any moment.
3. See what I have studied and built, with links to public code.
4. Find a safe way to contact me.
5. Use the site on a phone as easily as on a laptop, with keyboard or screen reader.

## Scope

In scope (release v1.0):

- A static personal website: home page with all eight content blocks (intro, education, subjects, activities, projects, plans, contact, privacy), a separate privacy page and a 404 page.
- Full Kazakh, Russian and English versions of all content, navigation, buttons, page titles and meta descriptions.
- Responsive layout (mobile menu at 860 px and below), keyboard accessibility, reduced-motion support.
- Deployment to InfinityFree on a free subdomain over HTTPS.

## Constraints

- Free hosting only: InfinityFree, free subdomain, no paid domain or hosting.
- Free tier of the AI tools only; no paid subscriptions.
- Deadline: 6 December 2026, 23:59 (UTC+5).
- Public repository: no secrets, no private data, no grades or documents.
- The automated grader requires specific markers (`data-testid="lang-kk|lang-ru|lang-en|menu"`, `data-section="…"`, `<html lang>` changes).

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | AI-generated text contains fabricated achievements or details | Medium | High | Every claim checked against facts I supplied; unknown details (dates, olympiad level, project stacks) left out instead of guessed |
| RK-02 | Machine-translated Kazakh or Russian is wrong or unnatural | Medium | Medium | Translations reviewed by me; consistent glossary for nav labels |
| RK-03 | Oversharing personal data in a public repository | Low | High | Data classification in `02_content_privacy.md`; no phone, address, photo or grades |
| RK-04 | InfinityFree SSL or anti-bot page interferes with HTTPS or automated checks | Medium | High | Request the free SSL certificate early, force HTTPS in `.htaccess`, test the public URL after upload |
| RK-05 | Deadline pressure leads to untested release | Medium | High | Automated Playwright test suite runs in seconds; two short iterations |
| RK-06 | Similarity with another student's site | Low | High | Original design (topographic "trail" theme) and own content; no copied template |

## Exclusions

- No login or authentication (`has_auth: false`): there is no private content, so a login would be cosmetic and receives no credit.
- No contact form, database or PHP: contact is through a public GitHub profile, so no personal data is collected or stored.
- No analytics, cookies, ads, external fonts or CDN libraries.
- No photographs of me or other people.
- No additional languages beyond kk, ru, en in v1.0.

## Backlog and iterations

Prioritised backlog (MoSCoW). IDs refer to `requirements.csv`.

| Rank | Item | Priority | Iteration | Status |
| --- | --- | --- | --- | --- |
| 1 | Page skeleton with eight `data-section` blocks (FR-02…FR-08) | Must | 1 | Done |
| 2 | Content file with English text, separated from HTML (NFR-06) | Must | 1 | Done |
| 3 | Language switcher with `<html lang>` update (FR-01) | Must | 1 | Done |
| 4 | Kazakh and Russian translations of all strings (FR-01, NFR-08) | Must | 1 | Done |
| 5 | Responsive layout and mobile menu (FR-10, NFR-01) | Must | 2 | Done |
| 6 | Accessibility: skip link, focus styles, landmarks, contrast (NFR-02) | Must | 2 | Done |
| 7 | Remember language, `?lang=` parameter (FR-09) | Should | 2 | Done |
| 8 | Security headers, HTTPS redirect, CSP, 404 page (NFR-04) | Should | 2 | Done |
| 9 | Scroll-reveal animation respecting reduced motion | Could | 2 | Done |
| 10 | Separate pages per section, more languages | Won't (v1.0) | — | Deferred |

### Iteration 1 — content and structure (5 Dec 2026, morning)

Goal: a working single page with all required content in three languages.
Delivered: requirements baseline, content inventory, design, page skeleton, content file, language switcher, translations.

### Iteration 2 — quality and launch readiness (5 Dec 2026, afternoon)

Goal: make the site responsive, accessible and secure, and prove it with tests.
Delivered: mobile menu, accessibility fixes, language persistence, privacy page, 404 page, `.htaccess`, automated test suite, agentic code review and fixes (see `05_ai_review.md`).

### Changes after supervision checkpoints

No teacher supervision checkpoints took place before submission (see [`08_checkpoints.md`](08_checkpoints.md)), so no changes came from a checkpoint. The changes between iteration 1 and iteration 2 came from automated tests and the independent AI review (`05_ai_review.md`).
