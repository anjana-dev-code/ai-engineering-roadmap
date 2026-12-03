import pandas as pd

employees = pd.DataFrame({
    "Name": ["Anaya", "Riya", "Meera", "Aarav", "Kabir"],
    "Age": [22, 25, 21, 28, 24],
    "Salary": [35000, 50000, 30000, 65000, 45000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
})

print(employees)

print("1.the first row:\n", employees.iloc[0])

print("2.the last two rows:\n",employees.iloc[3:5])

print("3.1-3 rows with index lables:\n", employees.loc[1:3])

print("4.only Name and Salary for rows 0 to 2:\n", employees.loc[0:2,["Name", "Salary"]])