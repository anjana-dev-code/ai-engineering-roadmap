import pandas as pd 

sales = pd.Series(
    [25000, 32000, 28000, 40000],
    index= ["Q1", "Q2", "Q3", "Q4"]
)

print(sales)

print("revenue of Q2:",sales.loc["Q2"])
print("revenue of Q4:",sales.iloc[3])