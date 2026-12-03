import pandas as pd 

store = pd.DataFrame({
    "Product": ["Laptop", "Phone", "Tablet", "Headphone"],
    "Price":[75000, 30000, 25000, 5000],
    "Quantity": [5, 10, 7, 15]
})

print(store)

print("the Product column:\n", store["Product"])

print("Product and Price:\n",store[["Product", "Price"]])