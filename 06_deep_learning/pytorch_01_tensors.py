import torch

x = torch.tensor([1,2,3])

print("1.print x:",x)
print("2.print x shape:",x.shape)

y = torch.tensor([10,20,30,40])

print("3.print y:",y)
print("4.print y shape:",y.shape)

a = torch.tensor([2,3]) #quantity
b = torch.tensor([10,20]) #price

print("5.add 5 to a:", a + 5)
print("6.a * b:", a * b)
print("7.a @ b:", a @ b)
print("8.a[0]", a[0])

c = torch.tensor([4,5])
d = torch.tensor([3,2])

print("9.add 10 to c:", c + 10)
print("10.multiply c and d:", c * d)
print("11.sum of multiplication of c and d:", c @ d)
print("12.c[1]", c[1])