import torch

x = torch.tensor(3.0)
target = torch.tensor(10.0)
w = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)
lr = 0.01

for steps in range(100):
    prad = w * x + b 
    loss = (prad - target) ** 2
    loss.backward()

    with torch.no_grad():
        w -= lr * w.grad
        b -= lr * b.grad

    w.grad.zero_()
    b.grad.zero_()

    print(steps + 1, loss.item())