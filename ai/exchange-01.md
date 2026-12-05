---
id: 1
date: 2026-12-05
tool: Claude (claude.ai, agent mode)
model: Claude Opus 5.5
stage: planning
---
## Prompt summary

I attached the course template zip, the assignment slides and the submission guide. I asked the AI to complete the whole TSIS #01 assignment and to format it according to the submission guide.

## Exact prompt

Attachments: `tsis01-template_1.zip`, `Lesson_14_-_Software_Engineering_-_TSIS_01.pdf`, `TSIS_01_Submission_Guide_1.pdf`

```
You must complete the form provided via the MS Forms link. This is MANDATORY.
Failure to do so will result in a score of 0.
All assignments are graded exclusively based on this form.
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.

Read the instructions in the file "TSIS #01 Submission Guide.pdf 1" carefully.

(https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=XhsIV2rmk0mOrxWwswkpPxJK0jJprshKoMYzgvOp8-RUNFc2QzMwVklRS01RN1o4WThSRTFFMk5CMi4u&classId=0bed18fe-caf9-4ed1-8979-9743f339c6c6&assignmentId=30a2663c-559c-4945-9aae-45af262034ef&submissionId=9340eebf-6a44-8104-4933-747341854d3e)
```

## Complete response

(Tool actions: the AI read both PDFs and unpacked the template to list its files. The visible reply follows.)

> I've read both PDFs and the template. Before I build anything I need some details from you, and there are a few steps only you can do.
>
> **Why I'm asking first:** the site has to be about you and has to be true. The guide also says "Report only real tests, real AI exchanges and real checkpoints." So I can't make up your biography, your test results or your teacher checkpoints. Whatever I invent could fail your course.
>
> **What I'll build once you reply** (into the template's exact folder structure):
> - **The website** in `src/`. It will be in Kazakh, Russian and English and work on mobile. It will include every marker the automated checker looks for: the `data-testid="lang-kk/ru/en"` buttons, `data-testid="menu"`, the `data-section` blocks, `<html lang>` switching, and a page with no horizontal scrolling at 375 px. It will be plain HTML/CSS/JS, so it uploads straight to InfinityFree with no build step.
> - **The written docs:**
>   - All the docs files `01`–`08`
>   - `requirements.csv` (at least 8 FR, 6 NFR, 6 US with Given/When/Then criteria, 2 iterations) and `tests.csv` (at least 12 tests)
>   - Mermaid diagrams (sitemap, use-case, component, desktop and mobile wireframes)
>   - README, AGENTS, LICENSES and `submission.json`
> - **The AI evidence:** this conversation with me is a real AI exchange. I'll save our exchanges word for word as `ai/exchange-01…06.md`, which covers planning, implementation, testing, debugging, refactoring and review.
> - **The `submission/` files:** `01_Report.pdf`, `02_Source.txt`, `03_AI_Evidence.pdf`, `04_Demo.txt` and `05_presentation.pptx`. They'll be built from the docs so they say the same thing.
> - **The git history:** a local repository with several meaningful commits, so you only have to push it.
>
> **What only you can do:**
> 1. Create the public GitHub repository `tsis01-<StudentID>` and push to it.
> 2. Create the InfinityFree account and subdomain, then upload `src/` to `htdocs`.
> 3. Run a manual test with at least one other person. I'll give you a short checklist, and you fill in the real results.
> 4. Fill in the real teacher checkpoints.
> 5. Fill in the MS Form, which uses your school login. I'll give you every value to paste in.
>
> **Please send me:**
> 1. Your student ID, full name (as it should appear), and group: `Tue, 13 - 16`, `Tue, 16 - 19` or `Thu, 14 - 17`
> 2. Your KBTU major and year, and your previous high school (name and city)
> 3. 4–8 subjects you've completed, each with a one-line description of what you did
> 4. Your hobbies and interests, your achievements (olympiads, certificates, awards), and your extracurricular activities (clubs, volunteering, sports)
> 5. 2–4 projects with a short description each, plus a GitHub or other link only if it's safe to publish
> 6. Your future study or career plans
> 7. Your contact details for the site: a university email or LinkedIn/GitHub. No phone number or home address.
> 8. Your InfinityFree subdomain if you already have one (for example `yourid.freedev.app`), or leave it blank and I'll use a placeholder you replace
> 9. The vibe-coding platform name you want to record. If this conversation is your AI tool, I'll record it as "Claude (claude.ai), Claude Opus 5.5".
> 10. Anything you want left off the site, and whether you want a photo. If you do, send it and tell me who owns it.
>
> Rough notes in any language are fine. I'll write the Kazakh, Russian and English versions. The deadline is **tomorrow, 6 December, 23:59**, so reply as soon as you can.

## Output used

- The plan: what the AI builds and what I must do myself (GitHub, InfinityFree, manual test, checkpoints, form).
- The list of facts to supply. It became the content inventory in `docs/02_content_privacy.md`.

## Problems found

- None in the plan itself. The AI correctly refused to invent biography, test results or checkpoints, which matches the integrity rules in the submission guide.
- I had not specified the hosting subdomain and full name yet, so placeholders were needed.

## Changes made

- I answered questions 1–7 in exchange 02 and gave GitHub as the only contact. I did not send a photo, so no photo is used. I left questions 8–10 open, so the AI used placeholders for the subdomain and full name and recorded Claude as the platform.

## Verification sources

- `TSIS_01_Submission_Guide_1.pdf` (repository structure, file formats, integrity rules)
- `Lesson_14_-_Software_Engineering_-_TSIS_01.pdf` (tasks T1–T8, required content)
