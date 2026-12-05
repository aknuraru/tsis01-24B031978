#!/usr/bin/env python3
"""
Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the
Markdown/CSV working sources, so the PDFs always say the same as the docs.

Usage: python3 tools/build_submission.py
Requires: pip install markdown playwright && python3 -m playwright install chromium
"""
import csv
import html
import json
import pathlib
import re

import markdown
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SUB = ROOT / "submission"
SUB.mkdir(exist_ok=True)
INFO = json.loads((ROOT / "submission.json").read_text(encoding="utf-8"))

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: "DejaVu Sans", "Noto Sans", Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1c2626; }
h1 { font-size: 20pt; color: #0b3a3a; border-bottom: 2px solid #0f6b6b; padding-bottom: 4px; page-break-before: always; margin-top: 0; }
h1.first { page-break-before: avoid; }
h2 { font-size: 13.5pt; color: #0a4d4d; margin-top: 18px; }
h3 { font-size: 11.5pt; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 8.6pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #c9c0ae; padding: 4px 5px; vertical-align: top; text-align: left; }
th { background: #ece5d6; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.6pt; background: #f3efe6; padding: 0 2px; }
pre { background: #f3efe6; padding: 8px; font-size: 8pt; white-space: pre-wrap; word-break: break-word; border-left: 3px solid #0f6b6b; }
pre code { background: none; }
img { max-width: 100%; border: 1px solid #ddd; margin: 6px 0; }
img.half { max-width: 48%; }
.cover { text-align: center; padding-top: 70mm; }
.cover h1 { border: none; font-size: 26pt; page-break-before: avoid; }
.cover p { font-size: 12pt; }
.toc li { margin: 2px 0; }
.small { font-size: 8.5pt; color: #555; }
blockquote { border-left: 3px solid #e0a458; margin-left: 0; padding-left: 10px; color: #46514f; }
"""


def md(path):
    text = (DOCS / path).read_text(encoding="utf-8") if not isinstance(path, pathlib.Path) else path.read_text(encoding="utf-8")
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    return body


def csv_table(path, cols=None):
    rows = list(csv.reader((DOCS / path).open(encoding="utf-8")))
    head, data = rows[0], rows[1:]
    idx = [head.index(c) for c in cols] if cols else list(range(len(head)))
    out = "<table><tr>" + "".join(f"<th>{html.escape(head[i])}</th>" for i in idx) + "</tr>"
    for r in data:
        out += "<tr>" + "".join(f"<td>{html.escape(r[i] if i < len(r) else '')}</td>" for i in idx) + "</tr>"
    return out + "</table>"


def img(rel, cls=""):
    p = ROOT / rel
    if not p.exists():
        return f'<p class="small">[missing image: {html.escape(rel)}]</p>'
    return f'<img class="{cls}" src="{p.as_uri()}" alt="{html.escape(rel)}">'


def section(title, inner, first=False):
    # drop the first-level heading inside the markdown (we add our own)
    inner = re.sub(r"^<h1>.*?</h1>", "", inner.strip(), count=1, flags=re.S)
    return f'<h1 class="{"first" if first else ""}">{html.escape(title)}</h1>{inner}'


def render_pdf(html_doc, out):
    tmp = SUB / "_tmp.html"
    tmp.write_text(html_doc, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox"])
        pg = b.new_page()
        pg.goto(tmp.as_uri())
        pg.pdf(path=str(out), format="A4", print_background=True,
               display_header_footer=True,
               header_template="<span></span>",
               footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777;">'
                               f'TSIS 01 · {html.escape(INFO["student_id"])} · page <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
               margin={"top": "16mm", "bottom": "18mm", "left": "14mm", "right": "14mm"})
        b.close()
    tmp.unlink()


def cover(title):
    return f"""<div class="cover">
<h1>{html.escape(title)}</h1>
<p><b>TSIS #01 — Vibe-Coded Personal Website</b><br>Software Engineering, KBTU</p>
<p>{html.escape(INFO["full_name"])}<br>Student ID {html.escape(INFO["student_id"])} · Group {html.escape(INFO["group"])}</p>
<p>Website: {html.escape(INFO["site_url"])}<br>Repository: {html.escape(INFO["repo_url"])}<br>
Release: {html.escape(INFO["release_tag"])} · Vibe-coding platform: {html.escape(INFO["vibe_platform"])}</p>
</div>"""


def build_report():
    parts = [cover("01 Report")]
    parts.append('<h1>Contents</h1><ol class="toc">' + "".join(f"<li>{t}</li>" for t in [
        "Requirements baseline and Agile plan (T1)", "Requirements, user stories and acceptance criteria",
        "Content, privacy and ethics (T2)", "Software design and UML (T3)", "Implementation (T4)",
        "Three-language experience (T5)", "Testing, security and quality (T6)", "Traceability and test results",
        "AI workflow and agentic review (T7)", "Deployment and launch (T8)", "Supervision checkpoints",
        "Reflection"]) + "</ol>")
    parts.append(section("1. Requirements baseline and Agile plan (T1)", md("01_requirements.md")))
    parts.append("<h1>2. Requirements, user stories and acceptance criteria</h1>"
                 "<p>Source: <code>docs/requirements.csv</code>.</p>" + csv_table("requirements.csv"))
    parts.append(section("3. Content, privacy and ethics (T2)", md("02_content_privacy.md")))
    d = md("03_design.md")
    d += "<h2>Rendered diagrams</h2>"
    d += "<h3>Sitemap</h3>" + img("docs/diagrams/sitemap.png")
    d += "<h3>Wireframes</h3>" + img("docs/diagrams/wireframe-desktop.png", "half") + " " + img("docs/diagrams/wireframe-mobile.png", "half")
    d += "<h3>Sequence diagram — language switching</h3>" + img("docs/diagrams/sequence-language-switch.png")
    d += "<h3>Use-case diagram</h3>" + img("docs/diagrams/use-case.png")
    d += "<h3>Component / class diagram</h3>" + img("docs/diagrams/component-diagram.png")
    parts.append(section("4. Software design and UML (T3)", d))
    parts.append(section("5. Implementation (T4)", md("../docs/evidence/initial-prompt.md") +
                         "<h2>First usable output</h2>" + img("docs/evidence/first-output-desktop-en.png", "half")))
    parts.append('<h1>6. Three-language experience (T5)</h1><p>See section "Three-language experience (T5)" at the end of chapter 4, and tests T-01, T-02, T-03, T-11, T-13, T-19 in chapter 8.</p>' + img("docs/evidence/tests/t01-ru.png", "half") + " " + img("docs/evidence/tests/t19-kazakh.png", "half"))
    parts.append(section("7. Testing, security and quality (T6)", md("04_testing.md")))
    parts.append("<h1>8. Traceability and test results</h1><p>Source: <code>docs/tests.csv</code>. "
                 "Each acceptance criterion AC-01…AC-12 maps to at least one test.</p>" +
                 csv_table("tests.csv", ["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date", "evidence", "fix"]))
    parts.append(section("9. AI workflow and agentic review (T7)", md("05_ai_review.md")))
    parts.append(section("10. Deployment and launch (T8)", md("06_deployment.md")))
    parts.append(section("11. Supervision checkpoints", md("08_checkpoints.md")))
    parts.append(section("12. Reflection", md("07_reflection.md")))
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(parts)}</body></html>'
    render_pdf(doc, SUB / "01_Report.pdf")


def build_ai_evidence():
    parts = [cover("03 AI Evidence")]
    files = sorted((ROOT / "ai").glob("exchange-*.md"))
    rows = ""
    for f in files:
        fm = re.search(r"^---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S).group(1)
        meta = dict(line.split(":", 1) for line in fm.splitlines() if ":" in line)
        rows += f"<tr><td>{f.stem}</td><td>{html.escape(meta.get('stage', '').strip())}</td><td>{html.escape(meta.get('date', '').strip())}</td><td>{html.escape(meta.get('tool', '').strip())}</td><td>{html.escape(meta.get('model', '').strip())}</td></tr>"
    parts.append("<h1>Overview</h1><p>Exact prompts and complete responses of the meaningful AI exchanges, with my evaluation "
                 "(output used, problems found, changes made, verification). The Markdown sources are in <code>ai/</code>.</p>"
                 "<table><tr><th>File</th><th>Stage</th><th>Date</th><th>Tool</th><th>Model</th></tr>" + rows + "</table>")
    for f in files:
        text = f.read_text(encoding="utf-8")
        fm = re.search(r"^---\n(.*?)\n---", text, re.S)
        meta_html = "<pre>" + html.escape(fm.group(1)) + "</pre>"
        body = markdown.markdown(text[fm.end():], extensions=["tables", "fenced_code", "sane_lists"])
        parts.append(f"<h1>{f.stem}</h1>{meta_html}{body}")
    parts.append(section("Agentic code review summary", md("05_ai_review.md")))
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(parts)}</body></html>'
    render_pdf(doc, SUB / "03_AI_Evidence.pdf")


if __name__ == "__main__":
    build_report()
    build_ai_evidence()
    print("built", [p.name for p in SUB.glob("*.pdf")])
