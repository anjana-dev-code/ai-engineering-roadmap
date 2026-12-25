import pandas as pd

bakery = pd.DataFrame({
    "Item_ID": [101, 102, 103, 104, 105, 106, 107],
    "Item": [
        "  croissant ",
        "CHOCOLATE CAKE",
        "donut",
        "  BLUEBERRY MUFFIN",
        "Sourdough Bread ",
        "CINNAMON ROLL",
        "chocolate brownie"
    ],
    "Category": [
        "pastry", "CAKE", "DONUT", "Muffin",
        " BREAD ", "pastry", "DESSERT"
    ],
    "City": [
        "ahmedabad", "MUMBAI", "Pune",
        "AHMEDABAD", "delhi", "Mumbai", "PUNE"
    ],
    "Order_Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07"
    ],
    "Price": [120, 450, 80, 150, 220, 100, 180]
})

print(bakery)