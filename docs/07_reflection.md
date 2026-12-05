# Reflection (400-600 words)

## From first prompt to launch

My first prompt was not "make me a personal website". I gave the AI the full assignment, the submission guide and the course template. The first thing it did was refuse to start building and ask me for facts. That showed me that context matters more than prompt wording: only information about me was missing.

The first usable output was a working one-page site in three languages. It had all eight required sections, a language switcher that changes `<html lang>`, a mobile menu and a privacy page. It looked finished, but it was not. An independent review agent read the code and found 14 problems. Several were real bugs I would not have noticed by clicking around:

- On the privacy and 404 pages, the "Skip to content" link took keyboard users back to the home page.
- The menu button's label stayed in English on Kazakh and Russian pages because two deferred scripts ran in the wrong order.
- The HSTS header could never be sent on InfinityFree, because TLS ends at a proxy.

The review also caught a Russian sentence in the wrong tense, and a privacy statement that promised "no cookies" even though the hosting provider sets one.

Between the first output and the release, the content became more honest and more consistent. The project links now say "My GitHub profile" where there is no public repository. The privacy text describes what really happens. The navigation uses the same term in all three languages.

## What I verified

I did not accept the AI's output because it looked right. I checked it in four ways:

1. **Automated tests.** A Playwright test suite runs 22 checks in a real browser. They cover language switching on every page, persistence after reload, no horizontal scroll at 375 and 320 px, the mobile menu, keyboard access, contrast, broken links and assets, `http://` URLs, behaviour with JavaScript off and behaviour with storage blocked. After the review I added tests that fail on the old code, so each fix is proven rather than claimed.
2. **Reading the facts.** I read every sentence against the facts I gave. The AI did not add a level to my olympiad result, a tech stack to my projects or a graduation year, because I never supplied them.
3. **Questioning the reviewer.** I rejected three suggestions. One claimed my project features might be invented, but they came from my own words. Another would have moved the shared header into JavaScript, which would break the no-JS fallback.
4. **Scanning for leaks.** I searched the whole git history for passwords, tokens, phone numbers and e-mail addresses.

## Remaining limitations

- Kazakh and Russian text without JavaScript: the fallback is English only.
- Automated tests run only in Chromium. Firefox and Safari are covered by manual testing.
- Two project cards link to my GitHub profile instead of their own repositories.
- The security headers depend on InfinityFree's Apache modules. The CSP has a `<meta>` fallback, but HSTS does not.
- InfinityFree's bot check can interfere with simple automated tools and adds a technical cookie.

## Next improvement

The next step is to publish the Movie Tracker and data pipeline repositories and link each project card to real code, with a short note on the stack and my role. After that I would generate separate `/kk/`, `/ru/` and `/en/` static pages from the same `content.js` with a small build script. That would keep one source of text but give every language its own indexable URL and a no-JS version, which fixes the biggest limitation of the current design.
