# Edition 23 — Build of the Week: feel the recall trade-off

AetherIQ Edition 23 explains what a vector database does. This exercise runs
the core trade-off on your own machine in about 20 minutes.

## What you need
- Python 3 (standard library only — no installs, no account)

## Steps
1. Save `search_recall.py` from this folder.
2. Run it: `python3 search_recall.py`
3. Read the output. The exact search checks all 4,000 vectors and defines
   recall@10 = 1.00. The partition search checks only the documents in the
   nearest clusters (nprobe = 1, 2, 4, 8) and prints how many of the true
   top 10 it found, and how long it took.
4. Change `CLUSTERS` to 8, run again, then to 128, and run again. Fewer,
   larger clusters behave more like exact search; more, smaller clusters
   are faster and miss more.
5. Change `N` to 40000 and watch the exact search slow down while the
   partition search barely changes. That gap is why real systems index.

## What you just ran
The partition search is the IVF idea from the edition: group vectors into
clusters ahead of time, search only the nearest clusters at question time.
Recall — the share of true nearest matches returned — is the number every
vector database is tuned around.
