#!/usr/bin/env python3
"""Replace the placeholders with real values in every text file.
Usage: python3 tools/set_identity.py "Full Name" yoursub.infinityfreeapp.com [vibe_project_url]
Afterwards rebuild: python3 tools/build_submission.py && node tools/build_presentation.js"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) < 3:
    sys.exit(__doc__)
name, host = sys.argv[1].strip(), sys.argv[2].strip().removeprefix("https://").removeprefix("http://").rstrip("/")
initials = "".join(w[0] for w in name.split()[:2]).upper()
vibe = sys.argv[3] if len(sys.argv) > 3 else "https://claude.ai"
repl = {"__FULL_NAME__": name, "__INITIALS__": initials, "__SITE_HOST__": host, "__VIBE_PROJECT_URL__": vibe}
n = 0
for f in ROOT.rglob("*"):
    rel = f.relative_to(ROOT).as_posix()
    # Never rewrite recorded history: AI exchanges, test runs, initial prompt.
    if (".git" in f.parts or not f.is_file() or rel.startswith(("ai/", "docs/evidence/"))
            or f.name in {"set_identity.py", "make_tests_csv.py"}):
        continue
    if f.suffix not in {".html", ".js", ".md", ".json", ".txt", ".csv", ".mmd", ".py"}:
        continue
    s = f.read_text(encoding="utf-8")
    t = s
    for a, b in repl.items():
        t = t.replace(a, b)
    if t != s:
        f.write_text(t, encoding="utf-8"); n += 1; print("updated", f.relative_to(ROOT))
print(f"{n} files updated; initials = {initials}")
