#!/usr/bin/env python3
"""Write docs/tests.csv from docs/evidence/tests/results.json plus the test
definitions below, then appends manual (M-) and deployed-site (D-) results
from docs/evidence/manual/manual_tests.csv. Usage: python3 tools/make_tests_csv.py"""
import csv, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFS = [  # test_id, ac_id, category, steps, expected, fix
 ("T-01","AC-01","language","Open / in EN and click RU (data-testid=lang-ru)","All data-i18n text, <title> and <html lang> are Russian",""),
 ("T-02","AC-02","language","Open /, /privacy.html and /404.html and click KK on each","All text Kazakh, <html lang>=kk on every page",""),
 ("T-03","AC-03","language","Open /?lang=kk and click EN","All text English, <html lang>=en",""),
 ("T-04","AC-04","content","Read the education section in kk, ru and en","KBTU, Information Systems, 3rd year and Lyceum No. 172 shown in each language",""),
 ("T-05","AC-05","links","Inspect the three project links","https GitHub URLs, target=_blank, rel contains noopener","Review R-07: two links relabelled 'My GitHub profile' because they go to the profile, not a repository"),
 ("T-06","AC-06","responsive","At 375 px tap data-testid=menu, then tap a link","Links hidden, then visible with aria-expanded=true and translated label; menu closes after link tap",""),
 ("T-07","AC-07","responsive","Load 3 pages x 3 languages at 375 px and 320 px","document scrollWidth <= viewport width (no horizontal scroll)",""),
 ("T-08","AC-08","privacy","Read the contact section in all languages; search the page for phone/address patterns","GitHub link present; no phone number or street address",""),
 ("T-09","AC-09","accessibility","On /, /privacy.html and /404.html press Tab, then Enter","Skip link is focused and visible first; Enter moves focus to #main on the same page","Review R-01: skip link on privacy/404 pointed to index.html#main; changed to #main and test extended to all pages"),
 ("T-10","AC-10","accessibility","Run automated a11y script (alt text, accessible names, unique ids, one h1, landmarks, WCAG AA contrast) on 3 pages x 3 languages","0 issues",""),
 ("T-11","AC-11","language","Choose RU, reload / without ?lang, then open /privacy.html","Site stays in Russian after reload and on another page",""),
 ("T-12","AC-12","content","Open subjects and plans sections","4 subject cards with descriptions and the career plan are shown",""),
 ("T-13","","language","Compare keys of CONTENT.kk/ru/en","Same 92 keys in all languages, no empty values, no untranslated copies of English","Review R-04/R-09: Kazakh/Russian wording and nav term made consistent"),
 ("T-14","","links","Crawl all internal links on 3 pages; watch network and console; grep source for http://","No broken links, no failed requests, no console errors, no http:// URLs",""),
 ("T-16","","browser","Check meta charset, viewport, <title> and CSP on every page","UTF-8, viewport, meaningful title (no placeholder), CSP present","Placeholder __FULL_NAME__ replaced with the student's real name"),
 ("T-17","AC-06","accessibility","Open the mobile menu and press Escape","Menu closes and focus returns to the menu button",""),
 ("T-18","","error-handling","Block localStorage (throws), then switch language","Language switching still works, no page errors",""),
 ("T-19","","language","Render the page in KK and measure Kazakh letters","Kazakh-specific letters present and rendered with real glyphs",""),
 ("T-20","","error-handling","Open / with JavaScript disabled","English content and all 8 data-section blocks are readable",""),
 ("T-21","","maintainability","Compare HTML fallback text with CONTENT.en (JS disabled)","Identical text for every data-i18n element","Review R-12: meta descriptions had drifted; tools/sync_fallback.py added"),
 ("T-22","AC-10","accessibility","Load /?lang=kk and /404.html?lang=ru","Menu aria-label in Kazakh on load; 404 has its own Russian description","Review R-02 and R-11 fixed"),
 ("T-23","AC-10","accessibility","List accessible names of project links","Each link distinguishable (name + description)","Review R-10: aria-describedby to project title"),
]
res = json.loads((ROOT/"docs/evidence/tests/results.json").read_text(encoding="utf-8"))
by_id = {r["test_id"]: r for r in res["results"]}
date = res["meta"]["date"]
out = ROOT/"docs/tests.csv"
# Manual and deployed-site results live in their own source file, so this
# script never has to preserve hand-edited rows in its own output.
manual_src = ROOT/"docs/evidence/manual/manual_tests.csv"
keep = list(csv.DictReader(manual_src.open(encoding="utf-8"))) if manual_src.exists() else []
fields = ["test_id","ac_id","category","steps","expected","actual","result","date","evidence","fix"]
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
    for tid, ac, cat, steps, exp, fix in DEFS:
        r = by_id.get(tid)
        if not r: continue
        w.writerow({"test_id":tid,"ac_id":ac,"category":cat,"steps":steps,"expected":exp,"actual":r["actual"],
                    "result":r["result"],"date":date,"evidence":r["evidence"] or "docs/evidence/tests/results.json","fix":fix})
    for r in keep: w.writerow(r)
print("rows:", len(DEFS), "+", len(keep))
