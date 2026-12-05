---
id: 5
date: 2026-12-05
tool: Claude (claude.ai, agent mode)
model: Claude Opus 5.5
stage: debugging
---
## Prompt summary

I sent my full name so that the placeholders could be replaced. Before that, I had created the hosting account `24b031978.freedev.app` with the AI's step-by-step help. While replacing the placeholders, the AI found and fixed a bug in its own helper script.

## Exact prompt

```
Ryskul Aknur
```

## Complete response

(Agent run. Visible text and actions in order.)

> I'll use "Ryskul Aknur" exactly as you wrote it, in Latin letters in all three languages, and fill in the address.

1. Ran `python3 tools/set_identity.py "Ryskul Aknur" 24b031978.freedev.app https://claude.ai`. Result: 16 files updated, initials RA.
2. Re-ran the full test suite on the local server: **22/22 PASS**. T-16 (meaningful title, no placeholder) now passes.

> The script also changed two historical records that must stay word for word: the run-2 results and the quoted review prompt. Restoring those to their original text:

3. `git status` showed that the script had also changed `ai/exchange-02.md`, `ai/exchange-03.md`, `docs/evidence/tests/run1/results.json`, `docs/evidence/tests/run2/results.json` and `tools/make_tests_csv.py`. These are recorded history: an exact prompt, earlier test outputs, and a fix note that describes the placeholder. Replacing text in them would falsify the evidence. Restored them with `git checkout`.

> My script had a real bug: it rewrote historical evidence files. I'm fixing it so it never touches recorded evidence again. That counts as a genuine debugging exchange, so I'll record it as exchange 05.

4. Changed `tools/set_identity.py` to skip `ai/`, `docs/evidence/` and `make_tests_csv.py`.
5. First verification attempt was invalid: `git stash` had also stashed the script fix, so the old script ran.

> That check was invalid: the stash also reverted my fix to the script, so it ran the old version. Checking properly this time, on a scratch copy:

6. Second verification: ran the fixed script on a scratch copy of the repository. Files touched in `ai/` or `docs/evidence/`: **0**. The `__FULL_NAME__` placeholder is still present, as it should be, in `ai/exchange-03.md` and `docs/evidence/tests/run2/results.json`.

> The fix works: evidence and AI records are no longer touched. Recording this exchange, then rebuilding the PDFs and the presentation.

7. Rebuilt `submission/01_Report.pdf`, `submission/03_AI_Evidence.pdf` and `submission/05_presentation.pptx` with the real name and URL.

## Output used

- Name and URL filled in across the site, README, `submission.json`, `02_Source.txt`, `04_Demo.txt` and `06_deployment.md`.
- The fixed `tools/set_identity.py`.

## Problems found

- **Bug:** the find-and-replace script had no exclusions, so it altered verbatim evidence (an exact AI prompt and old test results). It was caught by reviewing `git status` before committing.
- **Process mistake:** the first verification used `git stash`, which also hid the fix. The AI noticed this and verified again on a scratch copy.

## Changes made

- `tools/set_identity.py`: added exclusions for `ai/`, `docs/evidence/` and `make_tests_csv.py`.
- Restored the five historical files from git.

## Verification sources

- `git status` / `git diff --stat` before committing.
- Scratch-copy run: 0 evidence files touched.
- `tools/run_tests.py`: 22/22 PASS (`docs/evidence/tests/results.json`).
