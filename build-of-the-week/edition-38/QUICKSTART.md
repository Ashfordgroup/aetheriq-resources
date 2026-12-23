# Edition 38 Build of the Week — Teach a small model one narrow task

A verified exercise from the Edition 38 explainer on distillation. No new external release. Time: under an hour. Cost: two models you already have access to, 40 examples.

## What you are testing

Whether a cheap, small model, shown a large model's worked answers, can handle one narrow repeated task well enough — and what the accuracy gap on fresh work actually is.

## Steps

1. Pick ONE narrow task with a small set of answers. Example: sort support emails into five buckets (billing, shipping, returns, product question, other). Five buckets, no essays.
2. Gather 40 real examples. Split them: 20 teaching examples, 20 test examples. Keep the test set aside and do not show it to either model during teaching.
3. Run the large (teacher) model on the 20 teaching examples. Save for each: the example, the teacher's answer, and the teacher's one-line reason. Check each answer yourself. Fix or drop any the teacher got wrong — a student learns the teacher's errors as faithfully as its strengths.
4. Build the student prompt: the task instructions, the five bucket definitions, then the 20 worked examples (example → answer → reason), then the new item to sort.
5. Run the small (student) model on the 20 test examples with that prompt. Run the teacher on the same 20 test examples with no worked examples in its prompt.
6. Score both against the answers you marked correct before running anything. Record: teacher score /20, student score /20, and which buckets each one missed.
7. Write the decision down: if the student is within 2 of the teacher and its misses sit in low-cost buckets, the cheap tier is worth piloting on that task. If its misses cluster in one bucket, add teaching examples for that bucket and retest on 20 NEW examples — never retest on the teaching set.

## Scoring sheet

| | Teacher | Student |
|---|---|---|
| Correct out of 20 (fresh test set) | | |
| Misses by bucket | | |
| Cost per 20 (if known) | | |
| Time per answer | | |

## The two rules

- The test set is fresh work. A score on the teaching set proves memory, not learning.
- Check the teacher's teaching answers before the student sees them. Distillation copies the teacher, errors included.

From AetherIQ Edition 38, "Distillation — How a Small Model Learns From a Large One."
