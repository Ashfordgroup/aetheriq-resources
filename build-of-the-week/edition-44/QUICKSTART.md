# Build of the Week — Edition 44: Count what speculative decoding saves

A teaching exercise in plain Python. No installs, no model downloads.
It simulates draft-and-verify rounds so you can see how the acceptance
rate changes tokens gained per large-model pass.

## Run it (under 5 minutes)

Save as `spec.py` and run `python3 spec.py`:

```python
import random

def run_rounds(rounds=10000, draft_len=4, accept_rate=0.7, seed=44):
    rng = random.Random(seed)
    tokens = 0
    for _ in range(rounds):
        kept = 0
        while kept < draft_len and rng.random() < accept_rate:
            kept += 1
        # kept draft tokens + 1 replacement or bonus token per round
        tokens += kept + 1
    return tokens / rounds

for rate in (0.3, 0.5, 0.7, 0.9):
    print(f"acceptance {rate:.0%}: {run_rounds(accept_rate=rate):.2f} tokens per target pass")
for k in (2, 4, 8):
    print(f"draft length {k} at 70%: {run_rounds(draft_len=k):.2f} tokens per target pass")
```

## What to notice

- At 30% acceptance, a draft length of 4 gains little over writing one
  token per pass. At 90%, the same setup gains several tokens per pass.
- Longer drafts help only while acceptance stays high. Past the first
  rejection, the rest of the draft is thrown away.
- This is a simulation of the counting, not a serving benchmark. Real
  speed also depends on draft cost, hardware, and batch size.

Source for the method: arXiv:2612.35758 and arXiv:2612.37709.
