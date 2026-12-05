#!/usr/bin/env python3
"""
Automated test suite for the TSIS 01 website (see docs/04_testing.md).

Usage:
    python3 -m http.server 8765 --directory src &      # local
    python3 tools/run_tests.py http://localhost:8765    # or the public https URL

Writes docs/evidence/tests/results.json and screenshots to docs/evidence/tests/.
Requires: pip install playwright && playwright install chromium
"""
import json
import pathlib
import re
import sys
import datetime

from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765").rstrip("/")
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "evidence" / "tests"
OUT.mkdir(parents=True, exist_ok=True)
PAGES = ["/", "/privacy.html", "/404.html"]
LANGS = ["kk", "ru", "en"]
KAZAKH_LETTERS = "әғқңөұүһі"
PHONE_RE = re.compile(r"(\+7|8)[\s\-(]*7\d{2}[\s\-)]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}")

results = []


def record(test_id, ok, actual, evidence=""):
    results.append({"test_id": test_id, "result": "PASS" if ok else "FAIL",
                    "actual": actual, "evidence": evidence})
    print(f"{test_id}: {'PASS' if ok else 'FAIL'} - {actual}")


def shot(page, name):
    path = OUT / f"{name}.png"
    page.screenshot(path=str(path), full_page=False)
    return f"docs/evidence/tests/{name}.png"


def dict_for(page, lang):
    return page.evaluate("l => window.CONTENT[l]", lang)


def untranslated(page, lang):
    """Return data-i18n keys whose visible text differs from the dictionary."""
    return page.evaluate("""l => {
      const d = window.CONTENT[l], name = window.PROFILE.name, bad = [];
      document.querySelectorAll('[data-i18n]').forEach(el => {
        const k = el.getAttribute('data-i18n');
        const want = (d[k] || '').replace(/\\{name\\}/g, name);
        if (el.textContent.trim() !== want.trim()) bad.push(k);
      });
      return bad;
    }""", lang)


A11Y_JS = r"""
() => {
  const issues = [];
  const lum = c => { const v = c / 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(x => parseFloat(x)); return {r:p[0], g:p[1], b:p[2], a: p.length > 3 ? p[3] : 1}; };
  const L = c => 0.2126 * lum(c.r) + 0.7152 * lum(c.g) + 0.0722 * lum(c.b);
  const bgOf = el => { while (el) { const c = parse(getComputedStyle(el).backgroundColor);
      if (c && c.a > 0.5) return c; if (getComputedStyle(el).backgroundImage.includes('gradient')) return null; el = el.parentElement; }
    return {r:245, g:241, b:232, a:1}; };
  document.querySelectorAll('img').forEach(i => { if (!i.hasAttribute('alt')) issues.push('img without alt: ' + i.src); });
  document.querySelectorAll('[role=img]').forEach(i => { if (!i.getAttribute('aria-label')) issues.push('role=img without label'); });
  document.querySelectorAll('button, a[href]').forEach(b => {
    const name = (b.getAttribute('aria-label') || b.textContent || '').trim();
    if (!name) issues.push('control without accessible name: ' + b.outerHTML.slice(0, 80)); });
  const ids = {}; document.querySelectorAll('[id]').forEach(e => { ids[e.id] = (ids[e.id] || 0) + 1; });
  Object.keys(ids).forEach(k => { if (ids[k] > 1) issues.push('duplicate id: ' + k); });
  if (document.querySelectorAll('h1').length !== 1) issues.push('h1 count = ' + document.querySelectorAll('h1').length);
  if (!document.querySelector('main')) issues.push('no <main> landmark');
  if (!document.querySelector('nav')) issues.push('no <nav> landmark');
  document.querySelectorAll('[aria-controls]').forEach(e => { if (!document.getElementById(e.getAttribute('aria-controls'))) issues.push('aria-controls target missing'); });
  const seen = new Set();
  document.querySelectorAll('p, h1, h2, h3, a, button, span, li').forEach(el => {
    if (!el.offsetParent || !el.childNodes.length) return;
    const own = Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim());
    if (!own) return;
    const cs = getComputedStyle(el); const fg = parse(cs.color); const bg = bgOf(el);
    if (!fg || !bg || cs.opacity === '0') return;
    const l1 = L(fg), l2 = L(bg); const ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
    const size = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight) >= 700;
    const need = (size >= 24 || (bold && size >= 18.66)) ? 3 : 4.5;
    if (ratio < need) { const key = el.tagName + ':' + cs.color + '/' + ratio.toFixed(2);
      if (!seen.has(key)) { seen.add(key); issues.push('low contrast ' + ratio.toFixed(2) + ' < ' + need + ' on "' + el.textContent.trim().slice(0, 30) + '"'); } }
  });
  return issues;
}
"""


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        desk = dict(viewport={"width": 1366, "height": 900}, reduced_motion="reduce")
        mob = dict(viewport={"width": 375, "height": 812}, is_mobile=True, has_touch=True,
                   device_scale_factor=2, reduced_motion="reduce")

        # ---- T-01 AC-01: switch to Russian ----
        ctx = browser.new_context(**desk); pg = ctx.new_page()
        pg.goto(BASE + "/?lang=en"); pg.click('[data-testid="lang-ru"]')
        bad = untranslated(pg, "ru"); lang = pg.evaluate("document.documentElement.lang")
        title_ok = pg.title() == dict_for(pg, "ru")["meta.title"].replace("{name}", pg.evaluate("PROFILE.name"))
        record("T-01", not bad and lang == "ru" and title_ok,
               f"html lang={lang}; untranslated keys={len(bad)}; title in Russian={title_ok}", shot(pg, "t01-ru"))

        # ---- T-02 AC-02: Kazakh on every main page ----
        problems = []
        for path in PAGES:
            pg.goto(BASE + path); pg.click('[data-testid="lang-kk"]')
            if pg.evaluate("document.documentElement.lang") != "kk": problems.append(path + " lang")
            b = untranslated(pg, "kk")
            if b: problems.append(f"{path} untranslated {b}")
        record("T-02", not problems, "all 3 pages Kazakh, lang=kk" if not problems else "; ".join(problems), shot(pg, "t02-kk-404"))

        # ---- T-03 AC-03: back from Kazakh to English ----
        pg.goto(BASE + "/?lang=kk"); pg.click('[data-testid="lang-en"]')
        bad = untranslated(pg, "en"); lang = pg.evaluate("document.documentElement.lang")
        record("T-03", not bad and lang == "en", f"html lang={lang}; untranslated keys={len(bad)}", shot(pg, "t03-en"))

        # ---- T-04 AC-04: education content ----
        texts = {}
        for l in LANGS:
            pg.goto(BASE + f"/?lang={l}")
            texts[l] = pg.inner_text('[data-section="education"]')
        need = {"en": ["KBTU", "Information Systems", "3rd year", "172"],
                "ru": ["КБТУ", "Информационные системы", "3 курс", "172"],
                "kk": ["ҚБТУ", "Ақпараттық жүйелер", "3-курс", "172"]}
        missing = [f"{l}:{w}" for l in LANGS for w in need[l] if w not in texts[l]]
        pg.goto(BASE + "/?lang=en"); pg.locator('[data-section="education"]').scroll_into_view_if_needed()
        record("T-04", not missing, "KBTU, major, year, Lyceum 172 present in kk/ru/en" if not missing else f"missing {missing}", shot(pg, "t04-education"))

        # ---- T-05 AC-05: project links ----
        links = pg.eval_on_selector_all('[data-section="projects"] a', "as => as.map(a => [a.href, a.target, a.rel])")
        bad = [l for l in links if not l[0].startswith("https://github.com/") or l[1] != "_blank" or "noopener" not in l[2]]
        record("T-05", len(links) == 3 and not bad, f"{len(links)} links, all https GitHub, target=_blank, rel=noopener" if not bad else f"bad: {bad}")

        # ---- T-12 AC-12: subjects and plans ----
        n_sub = pg.locator('[data-section="subjects"] .card').count()
        plans = pg.inner_text('[data-section="plans"]')
        record("T-12", n_sub == 4 and "IT specialist" in plans, f"{n_sub} subject cards; plans text shown={'IT specialist' in plans}")

        # ---- T-08 AC-08: contact, no phone/address ----
        leaks = []
        for l in LANGS:
            pg.goto(BASE + f"/?lang={l}")
            body = pg.inner_text("body")
            if PHONE_RE.search(body): leaks.append(l + " phone")
            if re.search(r"(ул\.|улица|көшесі|street|кв\.)", body, re.I): leaks.append(l + " address")
        gh = pg.eval_on_selector('[data-section="contact"] a', "a => a.href")
        pg.locator('[data-section="contact"]').scroll_into_view_if_needed()
        record("T-08", gh == "https://github.com/aknuraru" and not leaks,
               f"contact link={gh}; phone/address found={leaks or 'none'}", shot(pg, "t08-contact"))

        # ---- T-11 AC-11: language remembered ----
        pg.goto(BASE + "/?lang=en"); pg.click('[data-testid="lang-ru"]')
        pg.goto(BASE + "/"); after_reload = pg.evaluate("document.documentElement.lang")
        pg.goto(BASE + "/privacy.html"); other_page = pg.evaluate("document.documentElement.lang")
        record("T-11", after_reload == "ru" and other_page == "ru",
               f"after reload lang={after_reload}; on privacy.html lang={other_page}", shot(pg, "t11-privacy-ru"))

        # ---- T-09 AC-09: skip link on every page (extended after review R-01) ----
        skip = []
        sk = ""
        for path in PAGES:
            pg.goto(BASE + path + "?lang=en"); pg.keyboard.press("Tab")
            first = pg.evaluate("document.activeElement.className")
            visible = pg.evaluate("document.activeElement.getBoundingClientRect().top >= 0")
            if path == "/": sk = shot(pg, "t09-skip-link")
            url_before = pg.url
            pg.keyboard.press("Enter"); pg.wait_for_timeout(200)
            focus = pg.evaluate("document.activeElement.id")
            same_page = pg.url.split("#")[0] == url_before.split("#")[0]
            skip.append((path, first == "skip-link" and visible and focus == "main" and same_page, f"{path}: Tab->.{first}, Enter->#{focus}, same page={same_page}"))
        record("T-09", all(o for _, o, _ in skip), "; ".join(t for _, _, t in skip), sk)

        # ---- T-10 AC-10: automated accessibility checks ----
        issues = []
        for path in PAGES:
            for l in LANGS:
                pg.goto(BASE + path + f"?lang={l}"); pg.wait_for_timeout(100)
                issues += [f"{path}?{l}: {i}" for i in pg.evaluate(A11Y_JS)]
        record("T-10", not issues, "0 issues on 9 page/language combinations" if not issues else f"{len(issues)} issues: " + " | ".join(issues[:6]))

        # ---- T-13: translation completeness ----
        pg.goto(BASE + "/")
        comp = pg.evaluate("""() => { const en = Object.keys(CONTENT.en), out = [];
          ['kk','ru'].forEach(l => en.forEach(k => { const v = CONTENT[l][k];
            if (typeof v !== 'string' || !v.trim()) out.push(l + ':' + k + ' missing'); }));
          ['kk','ru'].forEach(l => Object.keys(CONTENT[l]).forEach(k => { if (!(k in CONTENT.en)) out.push(l + ':' + k + ' extra'); }));
          return [en.length, out]; }""")
        same = pg.evaluate("""() => Object.keys(CONTENT.en).filter(k => ['kk','ru'].some(l => CONTENT[l][k] === CONTENT.en[k]))""")
        allowed = {"proj.movie.name", "proj.site.tag", "sub.devops.name", "contact.github"}  # proper names / tech terms
        same = [s for s in same if s not in allowed]
        comp_en = dict_for(pg, "en"); comp_kk = dict_for(pg, "kk"); comp_ru = dict_for(pg, "ru")
        prof_name = pg.evaluate("PROFILE.name")
        record("T-13", not comp[1] and not same, f"{comp[0]} keys x 3 languages, missing/extra={len(comp[1])}, identical-to-English={same or 0}")

        # ---- T-21: HTML fallback text equals English content (review R-12) ----
        drift = []
        ctxn = browser.new_context(java_script_enabled=False, **desk); pgn = ctxn.new_page()
        for path in PAGES:
            pgn.goto(BASE + path)
            pairs = pgn.eval_on_selector_all("[data-i18n]", "els => els.map(e => [e.getAttribute('data-i18n'), e.textContent.trim()])")
            for key, text in pairs:
                want = comp_en.get(key, "").replace("{name}", prof_name).strip()
                if text != want: drift.append(f"{path}:{key}")
        ctxn.close()
        record("T-21", not drift, "HTML fallback matches CONTENT.en for every data-i18n element on 3 pages" if not drift else f"drift: {drift[:8]}")

        # ---- T-22: menu label and 404 description translated on load (review R-02, R-11) ----
        pg.goto(BASE + "/?lang=kk")
        menu_label = pg.get_attribute('[data-testid="menu"]', "aria-label")
        pg.goto(BASE + "/404.html?lang=ru")
        desc = pg.get_attribute('meta[name="description"]', "content")
        ok = menu_label == comp_kk["menu.open"] and desc == comp_ru["meta.notFoundDescription"]
        record("T-22", ok, f"kk menu aria-label='{menu_label}'; ru 404 description='{desc}'")

        # ---- T-23: project links have distinguishable accessible names (review R-10) ----
        pg.goto(BASE + "/?lang=en")
        names = pg.eval_on_selector_all('[data-section="projects"] a', "as => as.map(a => a.textContent.replace(/\\s+/g,' ').trim() + ' | ' + (document.getElementById(a.getAttribute('aria-describedby')) || {}).textContent)")
        record("T-23", len(set(names)) == len(names) == 3, f"{len(set(names))} distinct link name+description pairs: {names}")

        ctx.close()

        # ---- T-06 AC-06 / T-17: mobile menu ----
        ctx = browser.new_context(**mob); pg = ctx.new_page()
        pg.goto(BASE + "/?lang=ru")
        btn = pg.locator('[data-testid="menu"]')
        hidden_before = not pg.is_visible("#site-nav a[href='#education']")
        btn.click(); pg.wait_for_timeout(150)
        expanded = btn.get_attribute("aria-expanded"); vis = pg.is_visible("#site-nav a[href='#education']")
        lab = btn.get_attribute("aria-label")
        m = shot(pg, "t06-mobile-menu-open")
        pg.click("#site-nav a[href='#projects']"); pg.wait_for_timeout(300)
        closed = btn.get_attribute("aria-expanded")
        record("T-06", btn.is_visible() and hidden_before and expanded == "true" and vis and closed == "false",
               f"menu visible; links hidden before; after tap aria-expanded={expanded}, links visible={vis}, label='{lab}'; closes after link tap={closed == 'false'}", m)
        btn.click(); pg.keyboard.press("Escape")
        record("T-17", btn.get_attribute("aria-expanded") == "false" and pg.evaluate("document.activeElement.dataset.testid") == "menu",
               "Escape closes menu and returns focus to the menu button")

        # ---- T-07 AC-07: no horizontal scroll at 375 and 320 px ----
        over = []
        for w in (375, 320):
            pg.set_viewport_size({"width": w, "height": 800})
            for path in PAGES:
                for l in LANGS:
                    pg.goto(BASE + path + f"?lang={l}")
                    sw = pg.evaluate("document.documentElement.scrollWidth")
                    if sw > w: over.append(f"{w}px {path}?{l} scrollWidth={sw}")
        pg.set_viewport_size({"width": 375, "height": 812}); pg.goto(BASE + "/?lang=kk")
        record("T-07", not over, "scrollWidth <= viewport on 18 page/language/width combinations" if not over else "; ".join(over), shot(pg, "t07-mobile-kk"))
        ctx.close()

        # ---- T-14: links, assets, console errors, insecure URLs ----
        ctx = browser.new_context(**desk); pg = ctx.new_page()
        failed, errors = [], []
        pg.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 and not r.url.endswith("/404.html") else None)
        pg.on("console", lambda m_: errors.append(m_.text) if m_.type == "error" else None)
        pg.on("pageerror", lambda e: errors.append(str(e)))
        hrefs = set()
        for path in PAGES:
            pg.goto(BASE + path, wait_until="networkidle")
            for h in pg.eval_on_selector_all("a[href]", "as => as.map(a => a.href)"):
                hrefs.add(h)
        internal = [h for h in hrefs if h.startswith(BASE)]
        broken = []
        for h in internal:
            r = pg.request.get(h.split("#")[0])
            if r.status >= 400: broken.append(f"{r.status} {h}")
        src_text = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "src").rglob("*") if f.suffix in {".html", ".css", ".js"})
        insecure = re.findall(r"http://[^\s\"')]+", src_text)
        record("T-14", not failed and not errors and not broken and not insecure,
               f"{len(internal)} internal links checked, broken={len(broken)}, failed requests={len(failed)}, console errors={len(errors)}, http:// URLs in source={len(insecure)}"
               + (f" :: {broken + failed + errors + insecure}" if (broken or failed or errors or insecure) else ""))

        # ---- T-16: meta tags on every page ----
        meta_bad = []
        for path in PAGES:
            pg.goto(BASE + path)
            if not pg.evaluate("!!document.querySelector('meta[charset]') && document.characterSet === 'UTF-8'"): meta_bad.append(path + " charset")
            if not pg.evaluate("!!document.querySelector('meta[name=viewport]')"): meta_bad.append(path + " viewport")
            t = pg.title()
            if len(t) < 10 or "__" in t: meta_bad.append(f"{path} title='{t}'")
            if not pg.evaluate("!!document.querySelector('meta[http-equiv=Content-Security-Policy]')"): meta_bad.append(path + " CSP")
        record("T-16", not meta_bad, "UTF-8, viewport, meaningful title and CSP on all pages" if not meta_bad else "; ".join(meta_bad))

        # ---- T-18: graceful failure when storage is blocked ----
        ctx2 = browser.new_context(**desk); pg2 = ctx2.new_page()
        pg2.add_init_script("Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });")
        errs = []; pg2.on("pageerror", lambda e: errs.append(str(e)))
        pg2.goto(BASE + "/?lang=en"); pg2.click('[data-testid="lang-kk"]')
        record("T-18", pg2.evaluate("document.documentElement.lang") == "kk" and not errs,
               f"localStorage blocked: switching still works (lang={pg2.evaluate('document.documentElement.lang')}), page errors={len(errs)}")
        ctx2.close()

        # ---- T-19: Kazakh-specific letters render ----
        pg.goto(BASE + "/?lang=kk")
        body = pg.inner_text("body")
        found = [ch for ch in KAZAKH_LETTERS if ch in body.lower()]
        fallback = pg.evaluate("""() => { const c = document.createElement('canvas').getContext('2d');
            c.font = getComputedStyle(document.body).font;
            return ['ә','ғ','қ','ң','ө','ұ','ү','һ','і'].map(ch => c.measureText(ch).width > 0); }""")
        pg.locator("h1").scroll_into_view_if_needed()
        record("T-19", len(found) >= 7 and all(fallback),
               f"Kazakh letters present: {''.join(found)} ({len(found)}/9); all have glyph width > 0", shot(pg, "t19-kazakh"))

        # ---- T-20: JavaScript disabled fallback ----
        ctx3 = browser.new_context(java_script_enabled=False, **desk); pg3 = ctx3.new_page()
        pg3.goto(BASE + "/")
        nojs = pg3.inner_text("main")
        record("T-20", "Kazakh-British Technical University" in nojs and pg3.locator('[data-section]').count() == 8,
               "with JavaScript off, English content and all 8 sections are readable")
        ctx3.close()
        ctx.close()
        browser.close()


if __name__ == "__main__":
    run()
    meta = {"base_url": BASE, "date": datetime.date.today().isoformat(), "browser": "Chromium (Playwright)"}
    (OUT / "results.json").write_text(json.dumps({"meta": meta, "results": results}, ensure_ascii=False, indent=2), encoding="utf-8")
    fails = [r for r in results if r["result"] == "FAIL"]
    print(f"\n{len(results) - len(fails)}/{len(results)} passed")
    sys.exit(1 if fails else 0)
