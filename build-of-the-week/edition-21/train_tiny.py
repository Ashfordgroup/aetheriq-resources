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
