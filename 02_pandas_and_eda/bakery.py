import pandas as pd 
import numpy as np 

bakery = pd.DataFrame({
    "Item_ID": ["101", "102", "103", "104", "105", "106"],
    "Item": ["Croissant", "Chocolate Cake", "Donut",
             "Brownie", "Sourdough Bread", "Muffin"],
    "Price": ["120", "450", "80", "150", "220", "invalid"],
    "Quantity": ["12", "5", "20", "10", "8", "15"],
    "Order_Date": [
        "2026-12-01",
        "2026-12-02",
        "2026-12-03",
        "2026-12-04",
        "2026-12-05",
        "invalid"
    ],
    "Category": ["Pastry", "Cake", "Donut",
                 "Dessert", "Bread", "Pastry"]
})

print("1.Dataset:\n",bakery)

print("2.Data type:\n",bakery.dtypes)
print("3.The current data type of Price:",bakery["Price"].dtype)

bakery["Item_ID"] = bakery["Item_ID"].astype(int)
bakery["Quantity"] = bakery["Quantity"].astype(int)
print("4.Converting values:\n",bakery.dtypes)

bakery["Price"] = pd.to_numeric(
    bakery["Price"],
    errors="coerce"
)
print("5.Covert values into numerical data types:\n",bakery["Price"])

print("6.count missing value in price after conversation:",bakery["Price"].isnull().sum())

bakery["Price"] = bakery["Price"].fillna(
    bakery["Price"].median()
)
print("7.Fill the invalid Price using the median:,\n",bakery["Price"])

bakery["Order_Date"] = pd.to_datetime(
    bakery["Order_Date"],
    errors="coerce"
)
print("8.Convert Order_Date using pd.to_datetime() and errors='coerce':\n",bakery["Order_Date"])

bakery["Year"] = bakery["Order_Date"].dt.year
print("9.Create a Year column:\n",bakery["Year"])

bakery["Month"] = bakery["Order_Date"].dt.month 
print("10.Create a month column:\n",bakery["Month"])

bakery["Day"] = bakery["Order_Date"].dt.day 
print("11.Create a day column:\n",bakery["Day"])

bakery["Day_Name"] = bakery["Order_Date"].dt.day_name()
print("12.Create a day name column:\n",bakery["Day_Name"])

print("13.Final dataframe:\n",bakery)
