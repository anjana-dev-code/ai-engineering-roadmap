import pandas as pd 

orders = pd.DataFrame({
    "Order_ID": [101, 102, 103, 104, 105],
    "Customer": ["Anaya", "Riya", "Meera", "Aarav", "Kabir"],
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Laptop"],
    "Price": [75000, 30000, 25000, 5000, 75000],
    "Quantity": [1, 2, 1, 3, 2],
    "City": ["Ahmedabad", "Mumbai", "Pune", "Delhi", "Ahmedabad"]
})

print("1.Ecommerce store data:\n",orders)

orders["Total"] = orders["Price"] * orders["Quantity"]
print("2.Add new column and calculate total:\n", orders)

orders["Discount"] = [0, 5, 10, 0, 15]
print("3:Add a Discount column:\n",orders)

orders.loc[2, "Price"] = 27000
print("4. Update price:\n", orders)

orders.loc[3, "City"] = "Bengaluru"
print("5.Change Aarav's city to Bengaluru:\n",orders)

orders.loc[len(orders)] = {
    "Order_ID": 106,
    "Customer": "Diya",
    "Product": "Smartwatch",
    "Price": 12000,
    "Quantity": 1,
    "City": "Ahmedabad"
}
print("6.Add a newly received customer order\n:", orders)

orders = orders.drop(columns=["Discount"])
print("7.Delete the Discount column:\n", orders)

orders = orders.drop(index=1)
print("8.Delete Riya's row:\n",orders)

