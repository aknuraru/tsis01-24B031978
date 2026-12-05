# Design

## Sitemap and wireframes

- Sitemap: [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd) (rendered: `diagrams/sitemap.png`)
- Desktop wireframe: [`diagrams/wireframe-desktop.svg`](diagrams/wireframe-desktop.svg) (`.png` alongside)
- Mobile wireframe, including the open-menu state: [`diagrams/wireframe-mobile.svg`](diagrams/wireframe-mobile.svg) (`.png` alongside)

The site has one main page (`index.html`) with eight sections, plus `privacy.html` and `404.html`. The assignment allows all `data-section` blocks on one page. A one-page layout keeps every section one click away from the top navigation.

## UML diagrams

All diagrams are editable Mermaid source in `docs/diagrams/`:

| Diagram | Kind | File |
| --- | --- | --- |
| Language switching | Sequence diagram | `sequence-language-switch.mmd` |
| Visitor goals | Use-case diagram (as Mermaid flowchart) | `use-case.mmd` |
| Site structure | Component / class diagram | `component-diagram.mmd` |
| Sitemap | Flowchart | `sitemap.mmd` |

## Architecture and page structure

The site is **static**: HTML, CSS and vanilla JavaScript with no build step, no framework and no server code. The `src/` folder is uploaded as it is to InfinityFree `htdocs/`.

```
src/
├── index.html          main page: header, 8 x <section data-section>, footer
├── privacy.html        full privacy statement
├── 404.html            not-found page (used by .htaccess)
├── .htaccess           HTTPS redirect, security headers, 404 handler
├── robots.txt
└── assets/
    ├── css/style.css   design tokens, layout, components, media queries
    ├── img/favicon.svg, topo.svg (original background contours)
    └── js/
        ├── content.js  ALL translatable text: CONTENT.kk / .ru / .en
        ├── i18n.js     language selection, rendering, persistence
        └── main.js     profile fields, mobile menu, scroll reveal, active nav link, footer year
```

Each page has a `<header>` (brand, navigation, language buttons, menu button), a `<main id="main">` and a `<footer>`. Every block that holds text has a `data-i18n="key"` attribute. The English text is also written in the HTML, so the page is still readable if JavaScript fails.

## Navigation

- Desktop (> 860 px): horizontal anchor navigation in a sticky header. The current section is highlighted while scrolling.
- Mobile (≤ 860 px): the navigation is hidden behind a menu button (`data-testid="menu"`, `aria-expanded`, `aria-controls`). It closes after a link is chosen, when Escape is pressed, or when the button is pressed again.
- The language buttons are **outside** the menu, so they are always visible and reachable in one tap on every page.
- A "Skip to content" link is the first focusable element.
- `privacy.html` and `404.html` have the same header and link back to the home page.

## Language switching

See the sequence diagram. In short:

1. `i18n.js` picks a language in this order: `?lang=` URL parameter → saved choice in `localStorage` → browser language (`kk`/`ru`) → `en`.
2. It fills every `[data-i18n]` element from `CONTENT[lang]` with `textContent`. HTML is never injected, so there is no XSS risk. It also translates `[data-i18n-attr]` attributes (currently `aria-label`, any attribute is supported), the `<title>` and the meta description.
3. It sets `<html lang>` to `kk`, `ru` or `en`, and sets `aria-pressed="true"` on the active button.
4. It rewrites links marked `data-keep-lang` so that other pages open in the same language. It saves the choice in `localStorage` (inside `try/catch`, because storage may be blocked) and updates the URL with `history.replaceState`, so the scroll position is kept and the link can be shared.

## Storage

- **Content:** a JavaScript object in `assets/js/content.js`. There is no database: the content changes rarely and is public.
- **User preference:** one `localStorage` key, `site-lang`, with values `kk|ru|en`. No cookies.
- **Source and backup:** the GitHub repository (with tag `v1.0`) and a local copy. The hosted copy is a deployment, not the master.

## Design decisions and trade-offs

### DD-01 — Client-side translation from one content file vs. three separate HTML copies

| | One page + `content.js` (chosen) | `/kk/`, `/ru/`, `/en/` copies |
| --- | --- | --- |
| Maintainability | One HTML structure; a new section is added once | Every change is made three times; versions drift |
| Consistency | Same structure in all languages, guaranteed | Easy to forget a block in one language |
| SEO / no-JS | Without JS only English is shown; search engines mostly index English | Each language indexable |
| Switching | Instant, keeps scroll position | Full page reload |

**Trade-off accepted:** weaker SEO for kk/ru and a dependence on JavaScript, in exchange for consistency and much less duplication. The `?lang=` parameter gives each language a shareable URL.

### DD-02 — Plain HTML/CSS/JS vs. a framework (React/Angular) or a CSS framework (Bootstrap/Tailwind)

I know Angular from Web Development, but a framework adds a build step, about 100+ KB of JavaScript and dependencies to audit, all for a mostly static page. Plain files upload directly to InfinityFree, load fast (about 72 KB total for the home page with CSS, JS and images, before compression) and have no third-party license or supply-chain risk.

**Trade-off accepted:** more hand-written CSS (I write my own grid and components) and no ready-made components.

### DD-03 — GitHub link instead of a contact form

A form needs PHP, spam protection and storage of visitors' personal data. It also adds input validation and an attack surface. A GitHub profile link meets the "clear contact method without unnecessary personal data" requirement.

**Trade-off accepted:** visitors without a GitHub account have no direct way to send a message.

### DD-04 — No photo, monogram avatar instead

A personal photo is a privacy and identity-theft risk on a public site and adds image weight. An initials monogram drawn in CSS is original, light and needs no license.

**Trade-off accepted:** the site is less personal.

## Reused components

No third-party code, CSS frameworks, icon sets or fonts are used. All code was written for this project with an AI coding assistant (see `ai/`) and reviewed by me. Reused **ideas only**:

| Idea | Source | License note |
| --- | --- | --- |
| "Skip link" accessibility pattern | WAI / WebAIM guidance (general technique) | Technique, no code copied |
| Force-HTTPS `.htaccess` rules | Common Apache `mod_rewrite` pattern documented by InfinityFree | Configuration pattern, no license required |

See `LICENSES.md`.

## Three-language experience (T5)

| Requirement | How it is met | Evidence |
| --- | --- | --- |
| Complete kk / ru / en versions of all content, navigation, buttons, messages and metadata | 92 keys per language in `content.js`, covering text, nav labels, button and menu `aria-label`s, page titles and meta descriptions of all 3 pages, and the 404 message. There are no forms, so there are no validation messages | T-13 (same 92 keys, none empty, none left in English), T-01…T-03 |
| Switch from every main page without getting lost | KK / RU / EN buttons are always visible in the header of `index.html`, `privacy.html` and `404.html`, outside the mobile menu. Switching keeps the scroll position and section. Links to other pages carry `?lang=` | T-02, T-11 |
| Consistent structure and terminology | One HTML structure for all languages. Nav labels use the same term as section titles (review R-04) | T-13, `05_ai_review.md` |
| Correct page language and UTF-8 | `<meta charset="utf-8">`, `.htaccess AddDefaultCharset UTF-8`, `<html lang>` set to kk/ru/en | T-01…T-03, T-16, T-19 |
| Kazakh and Cyrillic characters correct | Real Kazakh letters (ә ғ қ ң ө ұ ү һ і) in Cyrillic, rendered with system fonts that include them | T-19; checked again on the deployed site |
| Human review of translations | I wrote the Kazakh and Russian versions with AI help, then reviewed them. The review agent found 3 language problems (R-03, R-04, R-09), which I fixed. Russian avoids gendered past-tense verbs about me | `05_ai_review.md` |

Glossary used across languages:

| en | ru | kk |
| --- | --- | --- |
| About | Обо мне | Мен туралы |
| Education | Образование | Білім |
| Subjects | Предметы | Пәндер |
| Achievements | Достижения | Жетістіктер |
| Projects | Проекты | Жобалар |
| Plans | Планы | Жоспарлар |
| Contact | Контакты | Байланыс |
| Privacy | Конфиденциальность | Құпиялылық |
| Information Systems | Информационные системы | Ақпараттық жүйелер |
| KBTU | КБТУ | ҚБТУ |
