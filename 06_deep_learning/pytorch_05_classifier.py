import torch 
from torch.utils.data import TensorDataset, DataLoader

torch.manual_seed(42)

X = torch.rand(200, 2) * 10
y = (X.sum(dim=1, keepdim=True) > 10).float()

train_X, test_X = X[:160], X[160:]
train_y, test_y = y[:160], y[160:]

train_data = TensorDataset(train_X, train_y)
train_loader = DataLoader(train_data, batch_size=32, shuffle=True)

print("1.shapes:",X.shape, y.shape)
print("2.lenth:", len(train_loader))


