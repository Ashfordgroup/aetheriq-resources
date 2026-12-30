# Build of the Week — Edition 45: What does a KV cache weigh?

AetherIQ Edition 45 explains the KV cache: the saved keys and values a model keeps for every token it has already processed.

This exercise estimates that cache in plain Python. No installs. Runs in under a minute.

## Run it

Save this as `kv_cache.py` and run `python3 kv_cache.py`:

```python
def kv_cache_gb(layers, heads, head_dim, tokens, bytes_per_value=2, kv=2):
    # kv=2 because each token stores a key and a value, per layer, per head.
    values = layers * heads * head_dim * tokens * kv * bytes_per_value
    return values / 1_000_000_000

for tokens in (1000, 8000, 32000, 128000):
    print(tokens, round(kv_cache_gb(32, 32, 128, tokens), 2), "GB")
```

Output with the example settings (32 layers, 32 heads, head dimension 128, 2 bytes per value):

```
1000 0.52 GB
8000 4.19 GB
32000 16.78 GB
128000 67.11 GB
```

## Try this

1. Change `bytes_per_value` to 1. That is the size after a simple halving of precision. Watch every line halve.
2. Change `heads` to 8. Models that share keys and values across groups of heads store far less. Compare the 128,000-token line.
3. Put in the context length of a real chat your team runs. If the answer is larger than the memory on the card you planned to use, the session will not fit as-is.

## What this does not show

Real serving systems compress, share, page, and move parts of the cache. This script is a first estimate of the uncompressed size, not a serving benchmark.
