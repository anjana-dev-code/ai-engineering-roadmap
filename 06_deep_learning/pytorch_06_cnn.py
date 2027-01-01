import torch 
import torch.nn as nn

torch.manual_seed(42)

X = torch.rand(200, 1, 8, 8) * 0.2
y = torch.randint(0, 2, (200, 1)).float()

for i in range(200):
    pos = torch.randint(0, 8, (1,)).item()
    if y[i] == 1:
        X[i, 0, :, pos] = 1.0 
    else:
        X[i, 0, pos, :] = 1.0

model = nn.Sequential(
    nn.Conv2d(1, 8, kernel_size=3, padding=1),
    nn.ReLU(),
    nn.MaxPool2d(2),
    nn.Flatten(),
    nn.Linear(8 * 4 * 4, 1)
)

print("1.X shape:",X.shape)
print("2.output shape:", model(X[:3]).shape)