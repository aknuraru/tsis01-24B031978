---
id: 6
date: 2026-12-05
tool: Claude (claude.ai, agent mode)
model: Claude Opus 5.5
stage: refactoring
---
## Prompt summary

I sent three screenshots from the public site: the 404 page in Russian, the desktop page in Russian, and a phone in Kazakh with the padlock. I also reported that both GitHub links work and gave the result of the manual test with my friend Dana. The AI recorded the results and refactored the script that builds the traceability table, so that manual results have their own source file.

## Exact prompt

Attachments: `docs/evidence/deployed/404-ru.png`, `desktop-ru-2.png`, `mobile-kk-https.png`

```
While you're on the site, click both GitHub links and check they open your profile. No screenshot needed, just tell me. it works. The manual test. Give your phone or laptop to someone, a friend or family member, and ask them to: 

* switch the site to Kazakh, then to Russian
* find where you studied before university
* on the phone, open the menu and go to Projects
* find how to contact you
* tell you if anything was confusing or badly translated

 
Send me their first name, the device and browser they used, and what they said. Include any problems; problems are useful evidence. there was no error , my friend Dana . She used iPhone and she used safari , she said everything works good no typo mistakes occurred
```

## Complete response

(Agent run. Visible text and actions in order.)

> The live site checks out: HTTPS shows a padlock on the phone, Kazakh displays correctly, the 404 page is translated, and the GitHub links work. I'll record Dana's test and these checks. Instead of hand-editing the results table, I'll change the table generator to read manual test results from their own file; that real change becomes AI exchange 06 (refactoring).

1. Saved the three screenshots in `docs/evidence/deployed/`.
2. Created `docs/evidence/manual/manual_tests.csv` with:
   - M-01…M-06: the manual test by Dana on iPhone Safari, all PASS. It notes that Firefox was not tested.
   - D-01…D-05: checks on the deployed site (HTTPS padlock, Kazakh letters, custom 404, Russian on desktop, GitHub links), all PASS.
3. **Refactoring of `tools/make_tests_csv.py`.** Before, the script re-read its own output (`docs/tests.csv`) to keep hand-added M-/D- rows. That was fragile: a manual edit could be lost, and the output file was also an input. Now:
   - Manual and deployed results come from the separate source file `docs/evidence/manual/manual_tests.csv`.
   - Automated results still come from `results.json`.
   - The output is only written, never read back.

   The docstring was updated to match.
4. Regenerated `docs/tests.csv`: 33 rows, all PASS. AC-01…AC-12 are all covered.
5. Updated `docs/04_testing.md` (manual testing section: tester, device, results, what was not covered) and `docs/06_deployment.md` (hosted-site checks table, screenshot list).
6. Removed the SHA placeholders from `06_deployment.md` and `04_Demo.txt`. A commit cannot contain its own SHA, so the SHA goes only in the form, and `04_Demo.txt` says `Commit: v1.0` as the guide's template does.
7. Rebuilt the report and the AI evidence PDF.

## Output used

- Refactored `tools/make_tests_csv.py` and the new source file `docs/evidence/manual/manual_tests.csv`.
- Updated testing and deployment documents.

## Problems found

- In the old design, the generator depended on its own previous output. Running it after deleting `tests.csv` would have lost all manual results silently.
- The deployment doc asked for a SHA inside the tagged commit, which is impossible. The wording was corrected.
- Not verified: the http → https redirect and Firefox. These are listed as not tested rather than claimed.

## Changes made

- `tools/make_tests_csv.py` (refactor), `docs/evidence/manual/manual_tests.csv` (new), `docs/tests.csv` (regenerated), `docs/04_testing.md`, `docs/06_deployment.md`, `submission/04_Demo.txt`.

## Verification sources

- Ran the generator from a clean state: 22 automated + 11 manual/deployed = 33 rows. Every AC-01…AC-12 appears at least once, and every result is PASS.
- My screenshots from the public site and Dana's test, observed by me.
