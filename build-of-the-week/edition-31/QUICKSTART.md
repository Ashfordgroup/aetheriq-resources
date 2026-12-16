# Edition 31 quickstart: size one model three ways

Time: about 20 minutes. You need a model card with a parameter count. You do not need to download the model.

## The math

Weights only, decimal gigabytes:

| Format | Bytes per weight | 8 billion weights | Your model |
|---|---|---|---|
| FP16 or BF16 | 2 | 16 GB | |
| INT8 | 1 | 8 GB | |
| INT4 | 0.5 | 4 GB | |

INT8 allows 256 values. INT4 allows 16. Two 4-bit values are usually packed into one byte.

## What the math leaves out

1. Scales, and any zero points, for each group of weights.
2. Parts kept at higher precision.
3. The KV cache: saved work from earlier words, which grows with conversation length.
4. The program running the model, and room to work in.

## Before staff trust a shrunk model

1. Pick ten tasks whose right answers you already know.
2. Run the original and the quantized model on the same ten.
3. Score the answers, not how confident they sound.
4. Write down where the shrunk model slipped. There is no universal accuracy loss to borrow.

Source: https://huggingface.co/docs/transformers/en/quantization/concept_guide.md
