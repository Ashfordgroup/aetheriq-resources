# Edition 47 — Build of the Week: See reranking change an order

AetherIQ Edition 47 explains reranking: a fast search pulls a shortlist,
then a slower model re-reads the question with each passage and reorders
the list. This exercise shows that shape in about 20 minutes, with plain
Python and no installs.

## What you need

- Python 3 (standard library only)
- `rerank_demo.py` from this folder

## Run it

```
python3 rerank_demo.py
```

## What happens

1. Stage 1 scores six sample passages by simple word overlap with the
   question, "how do I reset the password for the billing portal".
   That is the cheap pass: it stands in for keyword or vector search.
2. Stage 2 re-scores each passage against the question as a pair,
   rewarding question phrases that appear in order and an exact hit on
   the key phrase. A real system uses a cross-encoder model here; this
   script uses phrase matching so you can read every step.
3. The script prints both orders and counts how many of the top three
   positions changed.

## What to notice

- A passage full of the right words in the wrong arrangement scores well
  in stage 1 and drops in stage 2.
- The passage that answers the question directly rises, even when its
  raw word overlap is not the highest.
- Stage 2 cannot promote a passage stage 1 never returned. In this demo
  every passage is in the pool; in a real system, widen the stage 1
  shortlist before you blame the reranker.

## Try it yourself

- Add a seventh passage that uses none of the question's words but still
  answers it, in different wording. Watch stage 1 bury it.
- Change the question to "how do I pay an invoice" and see which passage
  the reranker puts first.

This is a teaching exercise, not a production reranker. Production
systems use a trained cross-encoder model or a hosted reranking API,
tested on real questions from your own users.
