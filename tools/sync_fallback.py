#!/usr/bin/env python3
"""Copy English text from src/assets/js/content.js into the HTML fallback
(elements with data-i18n), so pages read correctly without JavaScript and the
two never drift apart. Usage: python3 tools/sync_fallback.py"""
import json, pathlib, re, subprocess, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
js = "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify({c:window.CONTENT.en,p:window.PROFILE}))"
data = json.loads(subprocess.check_output(["node", "-e", js, str(SRC / "assets/js/content.js")]))
en, name = data["c"], data["p"]["name"]
changed = 0
for page in ["index.html", "privacy.html", "404.html"]:
    path = SRC / page
    s = path.read_text(encoding="utf-8")
    def repl(m):
        global changed
        key = m.group(3)
        if key not in en:
            raise SystemExit(f"{page}: unknown key {key}")
        new = html.escape(en[key].replace("{name}", name), quote=False)
        if new != m.group(5):
            changed += 1
        return f"{m.group(1)}{new}{m.group(6)}"
    s = re.sub(r'(<(\w+)[^>]*\sdata-i18n="([^"]+)"[^>]*>)()([^<]*)(</\2>)', repl, s)
    path.write_text(s, encoding="utf-8")
print(f"fallback text updated in {changed} elements")
