import torch

inputs = torch.tensor([1.0,2.0,3.0])
weights = torch.tensor([4.0,5.0,6.0])
bias = 10.0

z = inputs @ weights + bias
output = torch.relu(z)

print("1.z:",z)
print("2.output:",output)

inputs2 = torch.tensor([2,1,4])
weights2 = torch.tensor([3,5,2])
bias2 = -25

z2 = inputs2 @ weights2 + bias2
output2 = torch.relu(z2)

print("3.z2:", z2)
print("4.output 2:", output2)