# Edition 41 Build of the Week — Size a LoRA Adapter Before You Train One

AetherIQ Edition 41 explains LoRA: freeze the base model, train two small
matrices (A and B) at each chosen layer. This sheet sizes that adapter on
paper in under an hour, before any training run.

## The one formula

For one square layer of width d, adapted at rank r:

    adapter parameters for that layer = r x (d + d) = 2 x r x d

For L adapted layers of the same width:

    total trainable parameters = L x 2 x r x d

Adapter file size at 2 bytes per parameter (half precision):

    bytes = total trainable parameters x 2

## Worked example

A model with layer width d = 4,096, and you adapt 32 layers.

| Rank r | Per layer | 32 layers | File at 2 bytes each |
|---:|---:|---:|---:|
| 4  | 32,768  | 1,048,576  | about 2 MB  |
| 8  | 65,536  | 2,097,152  | about 4 MB  |
| 16 | 131,072 | 4,194,304  | about 8 MB  |
| 64 | 524,288 | 16,777,216 | about 32 MB |

Full fine-tuning of the same 32 layers would train 32 x 4,096 x 4,096 =
536,870,912 parameters. Rank 8 trains about 256 times fewer.

## Steps

1. Write down your model's layer width and the layers you plan to adapt.
   The model card lists both.
2. Run the formula for ranks 4, 8 and 16. A short Python loop does it:

```python
d = 4096        # layer width
layers = 32     # layers you will adapt
for r in (4, 8, 16, 64):
    params = layers * 2 * r * d
    print(r, params, f"about {params * 2 / 1_000_000:.0f} MB at 2 bytes each")
```

3. Pick the smallest rank that could express your change. Format and tone
   changes are small. New judgement calls are larger.
4. Write down, before training, what would prove the rank too small: a
   held-out test set where the adapter misses cases that the base model
   plus a clear prompt gets right.
5. Train, test on the held-out set, and keep the adapter only if it beats
   the prompt baseline on that set.

## Notes

- B starts at zero in LoRA, so an untrained adapter changes nothing. If
  your run changes answers before training, something else moved.
- One base model can hold many adapters. Store them as separate files,
  named by task and date.
- Merging an adapter into the weights gives one file and, per the LoRA
  paper, adds no run-time step. Keep the unmerged adapter too, so you can
  retire or replace it.

Source for the method: Hu et al., "LoRA: Low-Rank Adaptation of Large
Language Models", https://arxiv.org/abs/2106.09685
