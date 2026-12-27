import torch

inputs = torch.tensor([1.0,2.0,3.0])
weights = torch.tensor([4.0,5.0,6.0])
bias = 10.0

z = inputs @ weights + bias
output = torch.relu(z)

print("1.z:",z)
print("2.output:",output)