import torch 

x = torch.tensor(2.0)
target = torch.tensor(10.0)

w = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)

pred = w * x + b
loss = (pred - target) ** 2

loss.backward()

print("1.pred:", pred)
print("2.loss:", loss)
print("3.dL/dW:", w.grad.item())
print("4.dL/db:", b.grad.item())