#1. FPL19: NumPy Array Analyzer

# import numpy as np

# numbers = input().split()

# arr = []

# for i in numbers:
#     arr.append(int(i))

# arr = np.array(arr)

# Maximum, minimum and mean
# print("Maximum:", np.max(arr))
# print("Minimum:", np.min(arr))
# mean = sum(arr) / len(arr)
# print("Mean:", format(mean, ".2f"))

# Elements at indices 1, 3, 5, ...
# print("Sliced Array:", arr[1::2])

# Add 5 to every element
# result = arr + 5
# print("Array after adding 5:", result)

#input/output pairs
#10 20 30 40 50
# Maximum: 50
# Minimum: 10
# Mean: 30.00
# Sliced Array: [20 40]
# Array after adding 5: [15 25 35 45 55]

# -10 0 20 -5 15
# Maximum: 20
# Minimum: -10
# Mean: 4.00
# Sliced Array: [ 0 -5]
# Array after adding 5: [-5  5 25  0 20]

# 7 13
# Maximum: 13
# Minimum: 7
# Mean: 10.00
# Sliced Array: [13]
# Array after adding 5: [12 18]


#2. FPL20: Pandas Filtering and Sorting

# import pandas as pd

# n = int(input())

# names = []
# marks = []
# attendance = []

# Read student records
# for i in range(n):
#     name, m, a = input().split()

#     names.append(name)
#     marks.append(int(m))
#     attendance.append(float(a))

# Create DataFrame
# data = {
#     "Name": names,
#     "Marks": marks,
#     "Attendance": attendance
# }

# df = pd.DataFrame(data)

# Filter eligible students
# eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

# Sort by marks descending and name alphabetically
# eligible = eligible.sort_values(
#     by=["Marks", "Name"],
#     ascending=[False, True]
# )

# Display result
# if len(eligible) == 0:
#     print("No Eligible Students")
# else:
#     print(eligible.to_string(index=False))
#     print("Total Eligible Students:", len(eligible))

# input/output pairs
# 4
# Asha 85 90
# Ravi 60 75
# Meera 70 80
# Karan 45 90
#  Name  Marks  Attendance
#  Asha     85        90.0
# Meera     70        80.0
#  Ravi     60        75.0
# Total Eligible Students: 3

# 3
# Asha 45 90
# Riya 80 60
# Karan 50 70
# No Eligible Students

# 4
# Riya 80 85
# Aditi 80 90
# Zoya 70 80
# Meera 80 75
#  Name  Marks  Attendance
# Aditi     80        90.0
# Meera     80        75.0
#  Riya     80        85.0
#  Zoya     70        80.0
# Total Eligible Students: 4

#3. FPL21: Missing-Value Cleaning and Group Summary

# import pandas as pd

# n = int(input())

# categories = []
# values = []

# for i in range(n):
#     category, value = input().split()
#     categories.append(category)
#     values.append(value)

# # Create DataFrame
# df = pd.DataFrame({
#     "category": categories,
#     "value": values
# })

# # Convert values into numeric data
# df["value"] = pd.to_numeric(df["value"], errors="coerce")

# # Count missing values
# missing_count = df["value"].isna().sum()

# # Fill missing values with category-wise mean
# df["value"] = df.groupby("category")["value"].transform(
#     lambda x: x.fillna(x.mean())
# )

# # Display number of missing values filled
# print("Missing Values Filled:", missing_count)

# # Calculate and display category averages
# averages = df.groupby("category")["value"].mean().sort_index()

# print("Category Averages:")
# for category, average in averages.items():
#     print(f"{category}: {average:.2f}")

# # Save cleaned data
# df.to_csv("cleaned_data.csv", index=False)

#input/output pairs
# 6
# A 10
# A NA
# A 20
# B 5
# B NA
# B 10
# Missing Values Filled: 2
# Category Averages:
# A: 15.00
# B: 7.50

# 4
# Science 80
# Math 90
# Science 100
# Math 70
# Missing Values Filled: 0
# Category Averages:
# Math: 80.00
# Science: 90.00

# 6
# B 4
# A NA
# B NA
# A 6
# B 8
# A NA
# Missing Values Filled: 3
# Category Averages:
# A: 6.00
# B: 6.00