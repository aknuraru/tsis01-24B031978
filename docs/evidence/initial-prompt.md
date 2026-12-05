# Exact initial prompt and first usable output

## Tool

- Tool: Claude (claude.ai, agent mode with file and shell tools)
- Model: Claude Opus 5.5
- Date: 5 December 2026, 12:16 and 12:28 (UTC+5)

The initial prompt was given in two messages. In the first message I attached three files: the course template (`tsis01-template_1.zip`), the assignment slides (`Lesson 14 - Software Engineering - TSIS 01.pdf`) and the submission guide (`TSIS #01 Submission Guide.pdf`). These files gave the AI the full requirements, the repository structure and the grader's rules (context engineering). The AI then asked for my personal facts, and the second message supplied them.

## Message 1 (exact text)

```
You must complete the form provided via the MS Forms link. This is MANDATORY.
Failure to do so will result in a score of 0.
All assignments are graded exclusively based on this form.
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.

Read the instructions in the file "TSIS #01 Submission Guide.pdf 1" carefully.

(https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=XhsIV2rmk0mOrxWwswkpPxJK0jJprshKoMYzgvOp8-RUNFc2QzMwVklRS01RN1o4WThSRTFFMk5CMi4u&classId=0bed18fe-caf9-4ed1-8979-9743f339c6c6&assignmentId=30a2663c-559c-4945-9aae-45af262034ef&submissionId=9340eebf-6a44-8104-4933-747341854d3e)
```

## Message 2 (exact text, my facts)

```
1) 24B031978, Tue 16-19; 2) Information Systems, 3 year, name:172 lyceum Almaty;3) Discrete Structures [everything related to math], web development [learned Django and angular], fundamental of business for information systems[about business field], devops[about deployment];4)) my hobbies is swimming and hiking , main achievement physics olympiad and I took 2 nd place , 5) 1) Kbtu movie-tracker [to add films to watchlist, review, star,filter], end to end data engineering pipeline;6) my career plan maybe to become an good it specialist and work in worldwide companies , 7) my GitHub: https://github.com/aknuraru; 8) ;
```

## First usable output

- Full source snapshot: [`first-output/`](first-output/) (identical to commit `41393b5`, "T4: first AI-generated version …")
- Screenshots: [`first-output-desktop-en.png`](first-output-desktop-en.png), [`first-output-mobile-kk.png`](first-output-mobile-kk.png)

What I checked in the first output before accepting it:

- All eight `data-section` blocks and the `data-testid` buttons exist.
- No invented facts: the olympiad level, the project tech stacks and the graduation year were **not** added, because I did not supply them.
- The site opens with no console errors (local server, Chromium).

Changes made after the first output are listed in `docs/05_ai_review.md` and in the git history.
