import pandas as pd

employees = pd.DataFrame({
    "Name": ["Anaya", "Riya", "Meera", "Aarav", "Kabir"],
    "Age": [22, 25, 21, 28, 24],
    "Salary": [35000, 50000, 30000, 65000, 45000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
})

print("DataFrame:\n",employees)

print("1.the first row:\n", employees.iloc[0])

print("2.the last two rows:\n",employees.iloc[3:5])

print("3.1-3 rows with index lables:\n", employees.loc[1:3])

print("4.only Name and Salary for rows 0 to 2:\n",employees.loc[0:2,["Name", "Salary"]])

print("5.employees with salary greater than 40,000:\n",
employees[employees["Salary"] > 40000])

print("6.employees working in HR:\n",employees[employees["Department"] == "HR"])

print("7.employees older than 22 AND earning more than 40,000:\n", 
employees[
    (employees["Age"] > 22) & 
    (employees["Salary"] > 40000)])

print("8.employees working in IT OR Finance:\n", 
employees[
    (employees["Department"] == "IT")|
    (employees["Department"] == "Finance")
])

print("9.Ascending order — smallest to largest:\n",
employees.sort_values(by="Salary"))

print("10.Salary in Descending order — largest to smallest:\n",
employees.sort_values(by="Salary", ascending= False))

print("11.Sort employees by Age from highest to lowest:\n",
employees.sort_values(by="Age", ascending= False))

print("12.Sort by Department alphabetically and Salary from highest to lowest within each department:\n",
employees.sort_values(
    by= ["Department", "Salary"],
    ascending= [True, False]
))

print("13.the first 3 rows:\n", employees.head(3))
print("14.the last 2 rows\n:", employees.tail(2))

print("15. Info:\n",employees.info())
print("16.Description:\n", employees.describe())