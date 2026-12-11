import pandas as pd 
import numpy as np 

clean_sales = pd.DataFrame({
    "Customer": ["Anaya", "Riya", "Meera", "Aarav", "Kabir", "Diya"],
    "Product": ["Laptop", "Phone", "Tablet", "Laptop", "Phone", "Tablet"],
    "Price": [75000, np.nan, 25000, 75000, np.nan, 30000],
    "Quantity": [1, 2, np.nan, 1, 3, 2],
    "City": ["Ahmedabad", "Mumbai", np.nan, "Delhi", "Pune", np.nan]
})

clean_sales["City"] = clean_sales["City"].fillna("Unknown")
print("1.Adding Unknown in place of missing city values:\n",clean_sales)

clean_sales["Price"] = clean_sales["Price"].fillna(clean_sales["Price"].median())
print("2.Filling missing price values using median:\n",clean_sales)

clean_sales["Quantity"] = clean_sales["Quantity"].fillna(clean_sales["Quantity"].median())
print("3.Filling missing qauntity values using median:\n",clean_sales)

clean_sales = clean_sales.copy()
print("4.Clean Dataset:\n",clean_sales)

print("5.Checking any missing values/n",clean_sales.isnull().sum())