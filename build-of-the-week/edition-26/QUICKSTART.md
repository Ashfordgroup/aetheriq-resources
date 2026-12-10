# Edition 26 Quickstart: Price a Fine-Tune Before You Buy One

Time: about 30 minutes. You need: a spreadsheet or paper, one real task, and a current vendor rate card. No training run and no upload of your data are required.

This is a verified exercise built from AetherIQ Edition 26's explainer, not a new external release.

## Terms
- Example: one input with the answer you wanted.
- Token: a word-piece, roughly a word or part of one.
- Epoch: one full pass over your dataset.
- Held-out set: examples the model never trains on, kept for an honest test.
- Serving (inference): running the model on real requests.
- RAG: retrieval-augmented generation — looking up your documents at question time.

## Steps
1. Pick one stable, repeated task, such as classifying tickets or extracting fields in a fixed format. Write down how many requests it gets per month.
2. Count your examples. Remove duplicates, errors and private data from the count, and set aside a held-out set.
3. Estimate average tokens per example, input plus answer. Dataset tokens = examples × average tokens.
4. Choose epochs to test, for example 3. Training tokens = dataset tokens × epochs.
   Illustrative arithmetic only: 4,000 examples × 1,500 tokens = 6,000,000 dataset tokens; × 3 epochs = 18,000,000 training tokens.
5. From a current rate card you open yourself, record: training price per million tokens, tuned-model input and output prices (or dedicated hourly price), minimum charges, and the date you read them. Do not reuse old prices from articles.
6. Training cost = training tokens ÷ 1,000,000 × training rate. Multiply by the number of attempts you realistically expect.
7. Monthly serving cost, per-token: (monthly input tokens ÷ 1,000,000 × input rate) + (monthly output tokens ÷ 1,000,000 × output rate). Hourly: hourly rate × hours the endpoint must stay on, including idle hours.
8. Add data-cleaning and evaluation time at your own hourly cost. Total year one = attempts + 12 × monthly serving + your time.
9. Price the alternatives on the same held-out examples: a clear prompt on the base model, and RAG if facts change. Note accuracy, not just cost.
10. Decide in one sentence: fine-tune only if volume is steady, the task barely changes, and the tuned total beats prompting and RAG on held-out examples.

## Worksheet
| Line | Your number |
|---|---|
| Examples / average tokens | |
| Dataset tokens / epochs / training tokens | |
| Rate card source and date read | |
| Training cost × attempts | |
| Monthly requests / input / output tokens | |
| Monthly serving cost | |
| Cleaning + evaluation time cost | |
| Year-one total: tuned / prompt / RAG | |
| Held-out accuracy: tuned / prompt / RAG | |
| Decision and why | |

## Cautions
- Each vendor counts tokens with its own tokenizer, so counts differ.
- A tuned model can cost more per token than the base model, and a dedicated endpoint bills idle hours.
- Never train on private or customer data without a clear right to use it and a retention check.
- Changing facts usually belong in RAG; changing instructions usually belong in the prompt.
