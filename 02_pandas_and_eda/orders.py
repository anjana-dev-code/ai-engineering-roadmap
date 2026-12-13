import pandas as pd

orders = pd.DataFrame({
    "Order_ID": [101, 102, 103, 102, 104, 103],
    "Customer": ["Anaya", "Riya", "Meera", "Riya", "Aarav", "Meera"],
    "Product": ["Laptop", "Phone", "Tablet", "Phone", "Laptop", "Tablet"],
    "Price": [75000, 30000, 25000, 30000, 75000, 25000]
})

print("1.Dataset:\n",orders)

print("2.Checking Duplicate dataset:\n",orders.duplicated())

print("3.Counting duplicate dataset:",orders.duplicated().sum())

print("4.Display duplicate rows:\n",orders[orders.duplicated()])

print("5.Remove duplicates:\n",orders.drop_duplicates())