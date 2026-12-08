import pandas as pd 

orders = pd.DataFrame({
    "Order_ID": [101, 102, 103, 104, 105],
    "Customer": ["Anaya", "Riya", "Meera", "Aarav", "Kabir"],
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Laptop"],
    "Price": [75000, 30000, 25000, 5000, 75000],
    "Quantity": [1, 2, 1, 3, 2],
    "City": ["Ahmedabad", "Mumbai", "Pune", "Delhi", "Ahmedabad"]
})

print("1.Ecommerce store data:",orders)

orders["Total"] = orders["Price"] * orders["Quantity"]
print("2.Add new column and calculate total:", orders)

