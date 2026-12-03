import pandas as pd 

store = pd.DataFrame({
    "Product": ["Laptop", "Phone", "Tablet", "Headphone"],
    "Price":[75000, 30000, 25000, 5000],
    "Quantity": [5, 10, 7, 15]
})

print(store)

print("1.the Product column:\n", store["Product"])

print("2.Product and Price:\n",store[["Product", "Price"]])

store["Total_Value"] = store["Price"] * store["Quantity"]
print("3.Total price:\n", store["Total_Value"])

store["Price"] = store["Price"] * 1.10
print("4.10% price increase:\n",store["Price"])

print("5. Shape of store:",store.shape)
print("6. Size of store:", store.size)
print("7. Data types of store:\n", store.dtypes)