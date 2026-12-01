import pandas as pd 

revenue = pd.Series(
    [25000, 32000, 28000, 40000],
    index= ["Q1", "Q2", "Q3", "Q4"]
)

print(revenue)

print("revenue of Q2:",revenue.loc["Q2"])
print("revenue of Q4:",revenue.iloc[3])

print("Q1 to Q3:\n", revenue.loc["Q1":"Q3"])
print("Extract the first two positions using:\n", revenue.iloc[0:2])

revenue.loc["Q2"] = 35000
revenue.loc["Q5"] = 45000

print(revenue)

add = revenue * 1.10
print("add 10%:\n", add)

print("Total revenue:", revenue.sum())
print("Average revenue:", revenue.mean())
print("Maximum revenue:", revenue.max())
print("Minimum revenue:", revenue.min())
print("Number of unique revenue values:",revenue.nunique())