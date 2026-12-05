# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Use | URL | HTTPS |
| --- | --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Website hosting | https://24b031978.freedev.app | Free SSL certificate issued in the InfinityFree client area and installed; forced in `.htaccess` |
| GitHub | Public source repository | https://github.com/aknuraru/tsis01-24B031978 | Yes (GitHub default) |
| Claude (claude.ai) | Vibe-coding platform (AI assistant) | https://claude.ai | Yes |

No paid hosting or domain was bought.

## Deployment steps

1. Create an InfinityFree account and a hosting account with a free subdomain (for example `24b031978.<extension>`).
2. In the client area, open **SSL Certificates** and request the free certificate for the subdomain. Wait until it shows "Active", then install it on the hosting account. (InfinityFree subdomains on some extensions get SSL automatically. Check the "SSL" status.)
3. Open **File Manager** (filemanager.ai) → `htdocs/`. Delete the default `index2.html` and the placeholder file. I used File Manager because the InfinityFree control panel (cpanel.infinityfree.com) was reported as unreachable on the status banner that day.
4. Upload the contents of `src/` with **Upload & Unzip** (`upload-to-htdocs.zip`): `index.html`, `privacy.html`, `404.html`, `robots.txt`, `.htaccess` and the `assets/` folder. The `.htaccess` file is hidden; make sure it was uploaded.
5. Wait a few minutes (InfinityFree caches), then open `http://` and `https://` versions of the URL and confirm that the `http://` version redirects to `https://`.
6. Run the checks below and record results.

## Public URL

https://24b031978.freedev.app

## Release tag

- Tag: `v1.0`
- Commit SHA: the commit that tag `v1.0` points to. Get it with `git rev-parse v1.0`; it is entered in the submission form. A commit cannot contain its own SHA, so it is not written here.

## Launch date

5 December 2026 (first public version online at about 13:25, UTC+5)

## Screenshots

Taken from the **deployed** site, saved in `docs/evidence/deployed/`:

- `desktop-ru.png`: home page in Russian on the public HTTPS URL, Safari on macOS, 5 Dec 2026 ✔
- `filemanager-htdocs-before-upload.png`: `htdocs` before upload (default files) ✔
- `desktop-ru-2.png`: home page in Russian, desktop ✔
- `mobile-kk-https.png`: phone, Kazakh, padlock in the address bar ✔
- `404-ru.png`: custom 404 page in Russian ✔

Local pre-deployment screenshots are in `docs/evidence/tests/`.

## Checks on hosted site

| Check | How | Result |
| --- | --- | --- |
| HTTPS works, padlock shown | Open the https URL on a phone | PASS: padlock shown (D-01, `deployed/mobile-kk-https.png`) |
| Automated suite on public URL | `python3 tools/run_tests.py https://24b031978.freedev.app` | Not run from the AI's environment: InfinityFree's browser check blocked the AI's web fetch (5 Dec, `client_error`), as expected (see Hosting limitations). Run from my own computer, or covered by the manual checks in this table |
| All three languages on every page | Click KK / RU / EN on `/`, `/privacy.html`, a wrong URL (404) | PASS: RU on desktop and on the 404 page, KK on phone (D-02…D-04); tester switched KK→RU (M-01) |
| Kazakh and Cyrillic letters display correctly (ә ғ қ ң ө ұ ү і) | Visual check in KK | PASS (D-02) |
| All navigation links and both GitHub links work | Click each | PASS (D-05, M-02…M-04) |
| All assets load (CSS, JS, favicon, background) | Visual check | PASS: styles, scripts, topographic background and monogram all render (screenshots) |
| Mobile layout and menu on a real phone | Open on phone, tap ☰ | PASS: Android phone (screenshot) and iPhone Safari (M-03) |
| Custom 404 page | Open `/abc` | PASS: custom 404 in Russian (D-03, `deployed/404-ru.png`) |

## Hosting limitations

- InfinityFree runs a browser-check (JavaScript/cookie test) on first visits. It can block simple scrapers and `curl`, but real browsers pass it. Confirmed on 5 Dec 2026: the AI's web-fetch tool got `client_error`, while Safari loaded the site normally.
- The free plan has daily limits on hits and CPU. The site is static and small, so it should stay well under them.
- Changes can take a few minutes to appear because of caching.
- `mod_headers` support on the free plan is not guaranteed. The security headers in `.htaccess` sit inside `<IfModule>`, so the site works either way, and the CSP is also set with a `<meta>` tag.
- No server-side e-mail or databases are used, so the free-plan limits on those do not apply.
