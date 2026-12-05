# Edition 21 Build of the Week — Train a Tiny Model Yourself

Time: about 20 minutes. You need: Python 3 (standard library only, nothing to install).

## What you will see
The same loop that trains large models, at kitchen-table scale: guess, score the guess with a loss, nudge the weight downhill, repeat. The script learns that `y = 3 * x` from five examples, starting from a wrong weight of 0.5.

## Steps
1. Save `train_tiny.py` from this folder and run it: `python3 train_tiny.py`
2. Read the printout. Step 0 shows a large loss (68.750). Each step, the weight moves toward 3.00 and the loss falls.
3. By the last step the learned weight is 3.00 and the loss is near zero — the model now gets the examples right.
4. Try breaking it: set the learning rate (`lr`) to 0.1 and run again. The weight jumps past the answer and bounces. Set it to 0.001 and it learns very slowly. That step size is why real training runs are tuned with care.
5. Try new data: change the examples to `y = 5 * x` and confirm the script learns 5.00 instead. Nothing in the script knows the answer in advance — it only follows the loss downhill.

## The script
```python
# Train a tiny model: learn y = 3*x from examples, stdlib only.
data = [(1,3),(2,6),(3,9),(4,12),(5,15)]
w = 0.5
lr = 0.01
for step in range(30):
    loss = sum((w*x - y)**2 for x,y in data)/len(data)
    grad = sum(2*(w*x - y)*x for x,y in data)/len(data)
    w = w - lr*grad
    if step % 5 == 0 or step == 29:
        print(f"step {step:2d}  weight={w:.3f}  loss={loss:.3f}")
print(f"Learned weight: {w:.2f} (true value: 3.00)")
```

Verified output (2026-12-05): loss falls from 68.750 at step 0 to 0.000 by step 29, and the learned weight is 3.00.
