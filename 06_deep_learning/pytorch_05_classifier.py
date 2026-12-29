import torch 
from torch.utils.data import TensorDataset, DataLoader
import torch.nn as nn 

torch.manual_seed(42)

X = torch.rand(200, 2) * 10
y = (X.sum(dim=1, keepdim=True) > 10).float()

train_X, test_X = X[:160], X[160:]
train_y, test_y = y[:160], y[160:]

train_data = TensorDataset(train_X, train_y)
train_loader = DataLoader(train_data, batch_size=32, shuffle=True)

print("1.shapes:",X.shape, y.shape)
print("2.lenth:", len(train_loader))

model = nn.Sequential(
    nn.Linear(2,8),
    nn.ReLU(),
    nn.Linear(8,1)
)

loss_fn = nn.BCEWithLogitsLoss() #sigmoid + bce
optimizer = torch.optim.Adam(model.parameters(), lr= 0.01) #coach

print("3.3 students' score:",model(train_X[:3]).shape)

for epoch in range(20):
    for xb, yb in train_loader:
        pred = model(xb) # forward
        loss = loss_fn(pred, yb) # how much wrong

        optimizer.zero_grad() # old gradients cleaned
        loss.backward() # new gradients
        optimizer.step() # correct a weight

    print("4.epoch:", epoch + 1)
    print("5.loss:", loss.item())

model.eval() # exam mode
with torch.no_grad():  # no training
    scores = model(test_X) # row score (z)
    probs = torch.sigmoid(scores) # 0 to 1
    preds = (probs >= 0.5).float() # 1=pass, 0=fail
    accuracy = (preds == test_y).float().mean()

print("6.test accuracy:",accuracy.item())

torch.save(model.state_dict(), "pass_fail_model_pt") #save

new_model = nn.Sequential(nn.Linear(2,8), nn.ReLU(), nn.Linear(8,1))
new_model.load_state_dict(torch.load("pass_fail_model_pt")) #load
new_model.eval()

student = torch.tensor([[6.0, 3.0]])
with torch.no_grad():
    print("7.pass chance:", torch.sigmoid(new_model(student)).item())

strong = torch.tensor([[9.0, 8.0]])
with torch.no_grad():
    print("8. passing chances:", torch.sigmoid(new_model(strong)).item())