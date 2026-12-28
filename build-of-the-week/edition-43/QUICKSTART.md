# Build of the Week — Edition 43: A tiny mixture-of-experts router

Time: about 20 minutes. Cost: $0. You need Python 3 and nothing else. No packages to install.

A verified exercise from Edition 43's explainer, not a new external release. The AetherIQ desk ran this code before the edition posted.

## What you build

Eight small experts and one router. Each token is two random numbers. The router scores all eight experts for the token, the top two run, and you count where 10,000 tokens went. The counts will not be even. That uneven spread is the load problem in every real mixture-of-experts model.

## The code — save as router.py

```python
import random
random.seed(43)
EXPERTS = 8
TOP_K = 2
# Router weights: one row per expert, two numbers per token.
router = [[random.gauss(0, 1) for _ in range(2)] for _ in range(EXPERTS)]

def route(token):
    scores = [sum(w * v for w, v in zip(row, token)) for row in router]
    top = sorted(range(EXPERTS), key=lambda e: scores[e], reverse=True)[:TOP_K]
    return top

counts = [0] * EXPERTS
for _ in range(10000):
    token = [random.gauss(0, 1), random.gauss(0, 1)]
    for e in route(token):
        counts[e] += 1
print("tokens per expert over 10,000 tokens (2 slots each):")
print(counts)
print("min/max =", round(min(counts) / max(counts), 2))
```

## Run it

```
python3 router.py
```

## What you should see

With seed 43, this desk's run printed:

```
tokens per expert over 10,000 tokens (2 slots each):
[3699, 2192, 3420, 1194, 2527, 3237, 3731, 0]
min/max = 0.0
```

One expert got no tokens at all, and the busiest got 3,731 of 20,000 slots. Nothing trained this router, so the spread is luck of the draw. In a trained model the same pull exists for a worse reason: an expert that helps gets picked more, gets more training, and helps more. That loop is why builders add balancing rules.

## Try next

1. Change TOP_K to 1 and run again. Watch the spread widen.
2. Add 0.5 to the starved expert's scores inside `route` and run again. That fixed push is a crude version of the per-expert bias terms real models use.
3. Change the seed. The starved expert changes. The pattern does not.
