# Build of the Week — Edition 34: A 20-Case Evaluation Harness

Time: under an hour. Cost: $0 beyond the AI tool you already use.
Source for the method: Anthropic, "Demystifying evals for AI agents" — https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

An evaluation harness runs a fixed set of test tasks through your AI, records every step, grades each result against rules you wrote in advance, and adds up the score. Build one small harness for one real task before you change a prompt, a model, or a tool.

## What you need
- One task your team already hands to AI (summarising a report, drafting a reply, extracting figures from a document).
- A spreadsheet or a plain text file.
- The AI tool you use today, unchanged.

## Steps
1. Write the pass rule first (5 minutes). One sentence per task type: what must the output contain, what must it never contain, and what end state counts as done.
2. Collect 20 real inputs (15 minutes). Use past requests. Include at least 4 awkward ones: a very long input, a very short one, one with a missing field, and one where the right answer is "I cannot tell from this."
3. Make the sheet. Columns: Case # | Input | Pass rule for this case | Grader (code / model / person) | Run 1 | Run 2 | Run 3 | Notes.
4. Pick the grader per case. Code or a checklist where the answer is exact (a figure, a date, a required phrase). A person for the 3-5 cases where judgment is the point. A second model with a written rubric only if you have more cases than a person can grade.
5. Run each case three times (20 minutes). Paste the same input each time. Mark pass or fail per run, and save the full output of every failed run — that saved record is the transcript.
6. Score it. A case passes the suite if it passes at least 2 of 3 runs. Write the suite score at the top: cases passed out of 20.
7. Read the failures before you change anything. Sort them: wrong answer, right answer in the wrong format, or a pass rule that was itself unclear. Fix the pass rule where the rule was the problem.
8. Freeze the sheet. This is your regression suite. Re-run the same 20 cases, unchanged, after every prompt change, model swap, or tool change, and compare the score with today's.

## Rules that keep the score honest
- Never edit a case after a run to make the score look better. Add a new case instead.
- Keep the awkward cases in. A suite of easy cases passes everything and tells you nothing.
- Grade the outcome (the end state), not only the final message. A confident answer can still leave the wrong figure in the sheet.

## What done looks like
One sheet, 20 cases, three runs each, a score out of 20, and a short failure list you can act on. That sheet is the before picture for every change you make next.
