# Edition 37 Build of the Week — The 12-Example Synthetic Data Check

Time: under an hour. Cost: $0. You need: 3 real examples you trust, and a model you can prompt.

Synthetic data is training material a model writes instead of a person. This exercise shows you, on a small set you can check by hand, why the checker and the real-data mix decide whether it helps.

## Steps

1. Pick one narrow job (for example: classify a customer email, or answer one repeated question).
2. Write down 3 real seed examples, each with its correct answer. Check them yourself.
3. Ask the model to write 12 new examples in the same shape. Vary topic, difficulty and wording on purpose.
4. Check every new answer. For maths, recompute it. For code, run the tests. For text, check it against the source it should come from. Mark each one pass or fail.
5. Drop near-duplicates. If two examples teach the same case in different words, keep one.
6. Count what survives. Write down: generated 12, passed the check (n), duplicates dropped (n), kept (n).
7. Mix the kept examples back in with the 3 real seeds. Write down the ratio of synthetic to real.
8. Write one line on what the failures had in common. That line is your filter rule for the next round.

## What good looks like

- A checker that can actually test an answer, not a second opinion from the same model.
- Real data kept and added to, never replaced.
- A kept count well below 12. If everything passes, your check is too weak.

## The failure mode to avoid

Training each new round only on the last round's output, with no checker and no real data, is the loop researchers call model collapse: rare cases vanish first, and the range narrows every round.
