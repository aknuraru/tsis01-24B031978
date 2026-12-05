// Builds submission/05_presentation.pptx from submission.json and test results.
// Usage: node tools/build_presentation.js   (needs: npm i pptxgenjs)
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const ROOT = path.resolve(__dirname, "..");
const info = JSON.parse(fs.readFileSync(path.join(ROOT, "submission.json"), "utf8"));
const res = JSON.parse(fs.readFileSync(path.join(ROOT, "docs/evidence/tests/results.json"), "utf8"));
const passed = res.results.filter(r => r.result === "PASS").length;
const total = res.results.length;
const img = p => path.join(ROOT, p);

// Palette taken from the website itself
const TEAL = "0F6B6B", DEEP = "0B3A3A", AMBER = "E0A458", CLAY = "A8471F";
const INK = "1C2626", SOFT = "46514F", TINT = "E7F0EF", WHITE = "FFFFFF", LINE = "D5DEDC";
const HEAD = "Cambria", BODY = "Calibri";

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.title = "TSIS 01 — Vibe-coded personal website";
pres.author = info.full_name;
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };

pres.defineSlideMaster({
  title: "DARK",
  background: { color: DEEP },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.5, w: 8.8, h: 1.3, fontFace: HEAD, fontSize: 40, bold: true, color: WHITE, valign: "bottom", align: "left", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 2.95, w: 8.8, h: 1.6, fontFace: BODY, fontSize: 16, color: "CFDCD6", valign: "top", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: WHITE },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.75, fontFace: HEAD, fontSize: 30, bold: true, color: DEEP, valign: "middle", align: "left", margin: 0 }, text: "" } },
    { text: { text: `TSIS 01 · ${info.student_id}`, options: { x: 0.5, y: 5.22, w: 5, h: 0.25, fontFace: BODY, fontSize: 9, color: "7A8785", margin: 0 } } },
  ],
  slideNumber: { x: 9.0, y: 5.22, w: 0.5, h: 0.25, fontFace: BODY, fontSize: 9, color: "7A8785", align: "right" },
});

const T = (o) => Object.assign({ isTextBox: true, fontFace: BODY, color: INK, margin: 0 }, o);
const card = (s, x, y, w, h, fill, name) =>
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill || TINT }, line: { color: fill || TINT }, objectName: name });
const circle = (s, x, y, d, txt, fill, color) => {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill } });
  s.addText(txt, T({ x, y, w: d, h: d, align: "center", valign: "middle", fontSize: 14, bold: true, color }));
};

// 1. Title
pres.addSection({ title: "Introduction" });
let s = pres.addSlide({ masterName: "DARK", sectionTitle: "Introduction" });
s.addText("Vibe-coded personal website", { placeholder: "title" });
s.addText([
  { text: `${info.full_name} · ${info.student_id} · Group ${info.group}`, options: { breakLine: true } },
  { text: "Software Engineering · TSIS #01 · KBTU", options: { breakLine: true } },
  { text: info.site_url, options: { color: AMBER } },
], { placeholder: "body" });
s.addShape(pres.shapes.OVAL, { x: 7.9, y: 0.45, w: 1.3, h: 1.3, fill: { color: AMBER }, line: { color: AMBER } });
s.addText("KK · RU · EN", T({ x: 0.6, y: 0.55, w: 4, h: 0.3, fontSize: 12, bold: true, color: AMBER, charSpacing: 3 }));
s.addNotes("Introduce yourself and the goal: a trilingual personal website built through a documented AI-assisted engineering process.");

// 2. Summary
pres.addSection({ title: "Overview" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Overview" });
s.addText("The project in one slide", { placeholder: "title" });
const stats = [
  [String(3), "languages", "Kazakh, Russian, English on every page"],
  [`${passed}/${total}`, "automated tests pass", "Playwright, real Chromium browser"],
  ["14", "review findings", "independent AI agent; 12 accepted, 2 corrected, 3 rejected"],
  ["0", "external libraries", "plain HTML, CSS, JS — about 72 KB"],
];
stats.forEach(([big, label, sub], i) => {
  const x = 0.5 + i * 2.3;
  card(s, x, 1.35, 2.1, 2.7, TINT, `stat-${i}`);
  s.addText(big, T({ x: x + 0.2, y: 1.55, w: 1.7, h: 0.9, fontFace: HEAD, fontSize: 40, bold: true, color: TEAL }));
  s.addText(label, T({ x: x + 0.2, y: 2.5, w: 1.7, h: 0.4, fontSize: 15, bold: true }));
  s.addText(sub, T({ x: x + 0.2, y: 2.95, w: 1.7, h: 0.95, fontSize: 12, color: SOFT, valign: "top" }));
});
s.addText("Static site on InfinityFree over HTTPS · public GitHub repository with tag v1.0 · every requirement traced to a test",
  T({ x: 0.5, y: 4.35, w: 9, h: 0.5, fontSize: 14, color: SOFT }));
s.addNotes("Summary of the report: what was built and how it was verified.");

// 3. Development history
pres.addSection({ title: "Development history" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Development history" });
s.addText("From first prompt to launch", { placeholder: "title" });
const steps = [
  ["1", "Requirements", "10 FR, 8 NFR, 9 user stories, 12 Given/When/Then criteria, backlog in 2 iterations"],
  ["2", "Privacy & design", "Data classification, sitemap, wireframes, UML in Mermaid, 4 design decisions"],
  ["3", "First AI output", "Full trilingual site from the requirements; saved as evidence"],
  ["4", "Test & review", "Test suite, independent agent review, fixes proven by new tests"],
  ["5", "Launch", "InfinityFree HTTPS, tag v1.0, tests re-run on the public URL"],
];
s.addShape(pres.shapes.LINE, { x: 0.95, y: 1.6, w: 8.1, h: 0, line: { color: LINE, width: 2 } });
steps.forEach(([n, h, d], i) => {
  const x = 0.5 + i * 1.85;
  circle(s, x + 0.2, 1.3, 0.6, n, i === 3 ? AMBER : TEAL, i === 3 ? INK : WHITE);
  s.addText(h, T({ x, y: 2.1, w: 1.7, h: 0.4, fontSize: 15, bold: true, color: DEEP }));
  s.addText(d, T({ x, y: 2.5, w: 1.7, h: 1.6, fontSize: 12, color: SOFT, valign: "top" }));
});
s.addText("Two iterations: (1) content and structure · (2) quality, accessibility and security",
  T({ x: 0.5, y: 4.45, w: 9, h: 0.4, fontSize: 14, italic: true, color: TEAL }));
s.addNotes("Walk through the timeline. No teacher checkpoints were held before submission; feedback came from tests, the AI review and a manual tester.");

// 4. Key features with screenshots
pres.addSection({ title: "Key features" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Key features" });
s.addText("What a visitor gets", { placeholder: "title" });
s.addImage({ path: img("docs/evidence/tests/t01-ru.png"), x: 0.5, y: 1.25, w: 4.6, h: 4.6 * 900 / 1366, altText: "Home page in Russian, desktop" });
s.addImage({ path: img("docs/evidence/tests/t06-mobile-menu-open.png"), x: 5.4, y: 1.25, w: 1.6, h: 3.45, sizing: { type: "cover", w: 1.6, h: 3.45 }, altText: "Mobile menu open, Russian" });
s.addText([
  { text: "Language switch on every page", options: { bullet: true, breakLine: true } },
  { text: "Choice remembered, shareable ?lang=", options: { bullet: true, breakLine: true } },
  { text: "Mobile menu, no sideways scroll", options: { bullet: true, breakLine: true } },
  { text: "Keyboard & screen reader ready", options: { bullet: true, breakLine: true } },
  { text: "Works with JS off", options: { bullet: true } },
], T({ x: 7.25, y: 1.3, w: 2.3, h: 3.8, fontSize: 13, paraSpaceAfter: 8, valign: "top" }));
s.addText("Desktop (RU) and mobile menu (RU) — real screenshots from the test run", T({ x: 0.5, y: 4.4, w: 4.6, h: 0.35, fontSize: 10, color: SOFT }));
s.addNotes("Demo the site live if possible: switch KK/RU/EN, reload, open on phone.");

// 5. Architecture
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Key features" });
s.addText("How it works", { placeholder: "title" });
const boxes = [
  ["content.js", "All text: 92 keys × kk, ru, en", TINT],
  ["i18n.js", "Picks language: ?lang → saved → browser → en; sets text, title, <html lang>", TINT],
  ["HTML pages", "index, privacy, 404 · data-i18n keys · English fallback", TINT],
  [".htaccess", "Force HTTPS, CSP, HSTS, 404 page", "FCEFD9"],
];
boxes.forEach(([h, d, f], i) => {
  const y = 1.25 + i * 0.95;
  card(s, 0.5, y, 4.6, 0.8, f, `arch-${i}`);
  s.addText(h, T({ x: 0.7, y: y + 0.08, w: 1.5, h: 0.64, fontSize: 15, bold: true, color: DEEP, valign: "middle" }));
  s.addText(d, T({ x: 2.2, y: y + 0.08, w: 2.8, h: 0.64, fontSize: 12, color: SOFT, valign: "middle" }));
});
s.addText("Design decisions", T({ x: 5.5, y: 1.25, w: 4, h: 0.4, fontFace: HEAD, fontSize: 20, bold: true, color: DEEP }));
s.addText([
  { text: "One page + one content file instead of 3 HTML copies — ", options: { bold: true } },
  { text: "consistency over per-language SEO", options: { breakLine: true } },
  { text: "Plain HTML/CSS/JS instead of Angular/Bootstrap — ", options: { bold: true } },
  { text: "fast, no dependencies, more hand-written CSS", options: { breakLine: true } },
  { text: "GitHub link instead of a contact form — ", options: { bold: true } },
  { text: "no visitor data stored", options: { breakLine: true } },
  { text: "Monogram instead of a photo — ", options: { bold: true } },
  { text: "privacy over personality" },
], T({ x: 5.5, y: 1.75, w: 4, h: 3.2, fontSize: 13, color: INK, paraSpaceAfter: 10, valign: "top" }));
s.addNotes("Explain the language-switching sequence and the trade-offs.");

// 6. Challenges
pres.addSection({ title: "Challenges" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Challenges" });
s.addText("Challenges and how they were solved", { placeholder: "title" });
const ch = [
  ["Keeping AI honest", "No invented awards, stacks or dates. Unknown details left out; reviewer's 'invented' claim rejected with evidence"],
  ["Hidden bugs", "Skip link left the page; menu label stayed English (script race). Found by agent review, proven fixed by new tests"],
  ["Hosting behind a proxy", "InfinityFree ends TLS at a proxy, so HSTS never fired. Fixed with X-Forwarded-Proto"],
  ["Three languages, one truth", "Russian tense, Kazakh grammar, mismatched nav terms. Glossary + completeness test"],
];
ch.forEach(([h, d], i) => {
  const x = 0.5 + (i % 2) * 4.6, y = 1.25 + Math.floor(i / 2) * 1.85;
  card(s, x, y, 4.4, 1.65, i === 1 ? "FCEFD9" : TINT, `ch-${i}`);
  circle(s, x + 0.2, y + 0.2, 0.5, String(i + 1), i === 1 ? AMBER : TEAL, i === 1 ? INK : WHITE);
  s.addText(h, T({ x: x + 0.85, y: y + 0.2, w: 3.4, h: 0.5, fontSize: 16, bold: true, color: DEEP, valign: "middle" }));
  s.addText(d, T({ x: x + 0.85, y: y + 0.75, w: 3.4, h: 0.8, fontSize: 12, color: SOFT, valign: "top" }));
});
s.addNotes("Pick one challenge to explain in detail, for example the deferred-script race.");

// 7. Testing and report summary
pres.addSection({ title: "Report summary" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Report summary" });
s.addText("Verification and traceability", { placeholder: "title" });
const cats = {};
res.results.forEach(r => { cats[r.result] = (cats[r.result] || 0) + 1; });
s.addChart(pres.charts.BAR, [{ name: "Tests", labels: ["Run 1 (first output)", "Run 2 (after review)", "Final run"], values: [18, 21, passed] }], {
  x: 0.5, y: 1.2, w: 4.6, h: 3.6, barDir: "bar", chartColors: [TEAL],
  showTitle: true, title: "Automated tests passed", titleFontSize: 13, titleColor: DEEP, titleFontFace: "+mn-lt",
  showValue: true, dataLabelPosition: "outEnd", dataLabelColor: INK, dataLabelFontSize: 12, dataLabelFontFace: "+mn-lt",
  catAxisLabelColor: SOFT, catAxisLabelFontSize: 11, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true,
  valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, valAxisMinVal: 0, valAxisMaxVal: 24,
});
s.addText([
  { text: "Report contents", options: { bold: true, color: DEEP, fontSize: 16, breakLine: true } },
  { text: "Requirements, backlog, iterations", options: { bullet: true, breakLine: true } },
  { text: "Privacy classification and risks", options: { bullet: true, breakLine: true } },
  { text: "Sitemap, wireframes, 4 UML diagrams", options: { bullet: true, breakLine: true } },
  { text: "Every AC-01…AC-12 → test → result", options: { bullet: true, breakLine: true } },
  { text: "Agent review: 17 decisions with evidence", options: { bullet: true, breakLine: true } },
  { text: "Deployment evidence and reflection", options: { bullet: true } },
], T({ x: 5.5, y: 1.25, w: 4, h: 3.6, fontSize: 14, paraSpaceAfter: 6, valign: "top" }));
s.addNotes("Run 1 had 19 tests; run 2 and later have 22. The remaining failure before the final run was the name placeholder.");

// 8. Limitations and next steps
s = pres.addSlide({ masterName: "DARK", sectionTitle: "Report summary" });
s.addText("Limitations and next step", { placeholder: "title" });
s.addText([
  { text: "Without JavaScript only English is shown · Firefox/Safari tested manually · two projects link to the GitHub profile", options: { breakLine: true } },
  { text: " ", options: { breakLine: true, fontSize: 8 } },
  { text: "Next: publish project repositories, then generate /kk/, /ru/, /en/ pages from the same content file", options: { color: AMBER } },
], { placeholder: "body" });
s.addNotes("Close with what you would do next and invite questions.");

pres.writeFile({ fileName: path.join(ROOT, "submission/05_presentation.pptx") }).then(f => console.log("written", f));
