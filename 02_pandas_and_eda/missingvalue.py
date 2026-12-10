import pandas as pd 
import numpy as np 

sales = pd.DataFrame({
    "Customer": ["Anaya", "Riya", "Meera", "Aarav", "Kabir", "Diya"],
    "Product": ["Laptop", "Phone", "Tablet", "Laptop", "Phone", "Tablet"],
    "Price": [75000, np.nan, 25000, 75000, np.nan, 30000],
    "Quantity": [1, 2, np.nan, 1, 3, 2],
    "City": ["Ahmedabad", "Mumbai", np.nan, "Delhi", "Pune", np.nan]
})

print("1.Dataset:\n", sales)

print("2.Detect missing values:\n",sales.isnull())
print("3.Count missing values in each column:\n",sales.isnull().sum())
print("4.Not missing values:\n",sales.notnull())
print("5.Count non missing values in each column:\n",sales.notnull().sum())

print("6.Remove missing values:\n",sales.dropna())