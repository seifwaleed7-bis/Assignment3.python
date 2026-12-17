import os
file_path = r"C:\Users\seif waleed\Downloads\dataset.csv.xlsx"
print(os.path.exists(file_path))
import pandas as pd
df = pd.read_excel(r"C:\Users\seif waleed\Downloads\dataset.csv.xlsx")
print(df.head())
print(df.columns.tolist())

import pandas as pd
import numpy as np



# Task 1: Extract Monthly Income
income = np.array(df["Monthly Income"])
print("Monthly Income:")
print(income)


# Task 2: Print data type
print("\nData Type:")
print(income.dtype)


# Task 3: Convert array to list
income_list = income.tolist()

print("\nPython List:")
print(income_list)

print("\nNumPy Array:")
print(income)

print("Difference: NumPy arrays support direct mathematical operations, while Python lists do not.")


# Task 4: Calculate total income
print("\nTotal using Python sum():", sum(income_list))
print("Total using NumPy:", np.sum(income))


# Task 5: Calculate average income
print("\nAverage Monthly Income:")
print(np.mean(income))


# Task 6: First and last 5 values
print("\nFirst 5 values:")
print(income[:5])

print("\nLast 5 values:")
print(income[-5:])


# Task 7: Highest and lowest income
print("\nHighest Income:")
print(np.max(income))

print("\nLowest Income:")
print(np.min(income))


# Task 8: Increase income by 10%
new_income = income * 1.10

print("\nIncome after 10% increase:")
print(new_income)


# Task 9: Count income greater than 5000
count = np.sum(income > 5000)

print("\nEmployees with income greater than 5000:")
print(count)


# Task 10: Extract Age
age = np.array(df["Age"])

print("\nAge Array:")
print(age)


# Task 11: Average Age
print("\nAverage Age:")
print(np.mean(age))


# Task 12: Combine Age and Monthly Income
combined = np.column_stack((age, income))

print("\nCombined Array:")
print(combined)

print("\nShape:")
print(combined.shape)


# Task 13: Number of rows and columns
rows, columns = combined.shape

print("\nNumber of Rows:", rows)
print("Number of Columns:", columns)