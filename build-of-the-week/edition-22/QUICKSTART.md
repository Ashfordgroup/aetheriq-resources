# Build of the Week — Edition 22: Score your own transactions for odd ones

The loop from Edition 22's explainer — baseline, score, threshold, review — as a
short Python script. Standard library only: no install, no account, no API key.

## What you need

- Python 3 on your machine (`python3 --version` to check).

## Steps (about 20 minutes)

1. Save the script below as `anomaly.py`.
2. Run it: `python3 anomaly.py`
3. Read the output. Amounts near the baseline score low and pass. The two planted
   odd amounts score high and are flagged for review — flagged means "a person
   looks", not "fraud".
4. Try your own numbers: replace the `normal` list with a month of real amounts
   from one account, and the `new_items` list with this week's items.
5. Tune the line: raise `THRESHOLD` to flag less, lower it to flag more. Every
   fraud system makes this trade-off — fewer false alarms means more misses.

## The script

```python
import statistics

# Past normal amounts for one account — your baseline record.
normal = [42.10, 38.50, 51.00, 44.75, 39.90, 47.20, 43.60, 40.00,
          49.30, 45.10, 41.80, 46.40, 39.20, 48.00, 44.00]

# New items to score.
new_items = [43.90, 1200.00, 41.25, 890.50, 46.10]

THRESHOLD = 3.0  # flag anything more than 3 typical steps from normal

centre = statistics.median(normal)
spread = statistics.median([abs(x - centre) for x in normal]) or 1.0

print(f"Baseline centre: {centre:.2f}  typical spread: {spread:.2f}")
for amount in new_items:
    score = abs(amount - centre) / spread
    verdict = "FLAG for review" if score > THRESHOLD else "pass"
    print(f"{amount:>10.2f}  score {score:6.1f}  {verdict}")
```

## What to notice

- The score is a distance, not a verdict. A flagged honest item is a false
  positive — the normal cost of catching real fraud.
- The baseline uses the median, not the average, so one old odd amount in the
  history does not drag "normal" toward itself.
- Real systems add context (device, place, time) before anyone acts. This
  script is the honest core: learn normal, score distance, send the far ones
  to a human.
