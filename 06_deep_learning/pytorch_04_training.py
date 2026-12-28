import torch 

x = torch.tensor(2.0)
target = torch.tensor(10.0)
w = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)
lr = 0.01

for step in range(5):
    pred = w * x + b #forward
    loss = (pred - target) ** 2 # loss
    loss.backward() #gradients

    with torch.no_grad(): #update
        w -= lr * w.grad
        b -= lr * b.grad

    w.grad.zero_()  # gradient saaf
    b.grad.zero_()

    print(step + 1, loss.item())