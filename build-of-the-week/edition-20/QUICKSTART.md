# Edition 20 Build of the Week — Measure Your Chatbot's Wait

Time: about 30 minutes. Cost: $0. Runs on your own machine; no cloud account, no API key.

Edition 20's explainer: a slow AI reply has three possible causes — the queue
for a free slot, the reading pass over your question (prefill), and the
one-token-at-a-time writing of the answer (decode). This build separates the
first two from the third with nothing but a stopwatch and a small script:
if the wait to the FIRST word is long, the queue or your long input is the
problem; if the first word is fast but the full answer drags, the answer's
length is the problem.

## What you need

- Python 3.10 or newer (standard library only — nothing to install)
- The AI app you actually use, and a phone stopwatch (or the app's own timestamps)

## Steps

1. Pick 10–20 questions you really ask in your work. Ask each one once, at
   your normal working hour, and note two numbers per question:
   seconds until the first word appears, and seconds until the answer ends.

2. Save the numbers as `waits.csv`:

   ```csv
   prompt,first_word_seconds,total_seconds
   price question,2.1,9.4
   long doc summary,6.8,31.2
   short reply,1.2,4.0
   ```

3. Save this as `waitcheck.py`:

   ```python
   import csv, statistics, sys
   rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "waits.csv")))
   first = sorted(float(r["first_word_seconds"]) for r in rows)
   total = sorted(float(r["total_seconds"]) for r in rows)
   def pct(v, p): return v[min(len(v) - 1, int(p * len(v)))]
   for name, v in (("First word", first), ("Full answer", total)):
       print(f"{name}: typical {statistics.median(v):.1f}s, slowest 5% about {pct(v, 0.95):.1f}s, worst {v[-1]:.1f}s (n={len(v)})")
   ```

4. Run it:

   ```
   python3 waitcheck.py waits.csv
   ```

   Sample output (from the 3-row sample above):

   ```
   First word: typical 2.1s, slowest 5% about 6.8s, worst 6.8s (n=3)
   Full answer: typical 9.4s, slowest 5% about 31.2s, worst 31.2s (n=3)
   ```

5. Read the result the explainer's way:
   - First word slow, full answer normal once it starts → queue or prefill.
     Shorten pasted documents, split long inputs, or run heavy jobs off-peak.
   - First word fast, full answer slow → decode. Ask for a shorter answer,
     a summary first, or bullet points instead of prose.
   - Both slow only at busy hours → you are sharing the chips. That is a
     scheduling fact, not a reason to buy a bigger plan on day one.

## Notes

- With only a few rows, the "slowest 5%" line is rough — it is the value near
  the top of your sorted list. Collect 20+ rows before you act on it.
- Keep the CSV. Next month's run against the same questions is your proof
  that a change helped.
