import pandas as pd

# ==========================================
# 1. CREATE A DATAFRAME
# ==========================================

data = {
    "Name": ["Arun", "Kumar", "Tineesh", "Priya", "Rahul"],
    "Age": [25, 30, 24, 28, 35],
    "Salary": [30000, 50000, 40000, 60000, 45000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}

df = pd.DataFrame(data)

print("\n1. Original DataFrame:")
print(df)


# ==========================================
# 2. DISPLAY DATA
# ==========================================

print("\n2. First 5 rows:")
print(df.head())

print("\n3. Last 5 rows:")
print(df.tail())

print("\n4. Number of rows and columns:")
print(df.shape)

print("\n5. Column names:")
print(df.columns)

print("\n6. Data types:")
print(df.dtypes)

print("\n7. DataFrame information:")
df.info()


# ==========================================
# 3. SELECT COLUMNS
# ==========================================

print("\n8. Select Name column:")
print(df["Name"])

print("\n9. Select multiple columns:")
print(df[["Name", "Salary"]])


# ==========================================
# 4. SELECT ROWS
# ==========================================

print("\n10. First row using iloc:")
print(df.iloc[0])

print("\n11. First row using loc:")
print(df.loc[0])


# ==========================================
# 5. FILTER DATA
# ==========================================

print("\n12. Employees earning above 40000:")
print(df[df["Salary"] > 40000])

print("\n13. Employees working in IT:")
print(df[df["Department"] == "IT"])

print("\n14. Employees older than 25:")
print(df[df["Age"] > 25])


# ==========================================
# 6. SORT DATA
# ==========================================

print("\n15. Sort by Salary (Ascending):")
print(df.sort_values("Salary"))

print("\n16. Sort by Salary (Descending):")
print(df.sort_values("Salary", ascending=False))


# ==========================================
# 7. ADD NEW COLUMN
# ==========================================

df["Bonus"] = df["Salary"] * 0.10

print("\n17. After adding Bonus column:")
print(df)


# ==========================================
# 8. UPDATE DATA
# ==========================================

df.loc[0, "Salary"] = 35000

print("\n18. After updating Arun's salary:")
print(df)


# ==========================================
# 9. DELETE COLUMN
# ==========================================

df = df.drop(columns=["Bonus"])

print("\n19. After deleting Bonus column:")
print(df)


# ==========================================
# 10. HANDLE MISSING VALUES
# ==========================================

print("\n20. Check missing values:")
print(df.isnull().sum())

print("\n21. Fill missing values:")
df = df.fillna({"Age": 0, "Salary": 0})

print(df)


# ==========================================
# 11. HANDLE DUPLICATES
# ==========================================

print("\n22. Check duplicate rows:")
print(df.duplicated())

print("\n23. Remove duplicate rows:")
df = df.drop_duplicates()

print(df)


# ==========================================
# 12. STATISTICAL OPERATIONS
# ==========================================

print("\n24. Average Salary:")
print(df["Salary"].mean())

print("\n25. Maximum Salary:")
print(df["Salary"].max())

print("\n26. Minimum Salary:")
print(df["Salary"].min())

print("\n27. Total Salary:")
print(df["Salary"].sum())

print("\n28. Employee Count:")
print(df["Name"].count())

print("\n29. Statistical Summary:")
print(df.describe())


# ==========================================
# 13. GROUP BY
# ==========================================

print("\n30. Average Salary by Department:")
print(df.groupby("Department")["Salary"].mean())


# ==========================================
# 14. VALUE COUNTS
# ==========================================

print("\n31. Employees per Department:")
print(df["Department"].value_counts())


# ==========================================
# 15. RENAME COLUMN
# ==========================================

df = df.rename(columns={"Name": "Employee_Name"})

print("\n32. After renaming column:")
print(df)


# ==========================================
# 16. SAVE DATA TO CSV
# ==========================================

df.to_csv("employees.csv", index=False)

print("\n33. Data saved successfully!")


# ==========================================
# 17. READ CSV FILE
# ==========================================

new_df = pd.read_csv("employees.csv")

print("\n34. Reading CSV file:")
print(new_df)


# ==========================================
# 18. SAVE DATA TO EXCEL
# ==========================================

# Requires: pip install openpyxl

df.to_excel("employees.xlsx", index=False)

print("\n35. Excel file created successfully!")


# ==========================================
# 19. READ EXCEL FILE
# ==========================================

excel_df = pd.read_excel("employees.xlsx")

print("\n36. Reading Excel file:")
print(excel_df)


# ==========================================
# 20. CONDITIONAL COLUMN
# ==========================================

df["Salary_Status"] = df["Salary"].apply(
    lambda salary: "High" if salary >= 45000 else "Low"
)

print("\n37. Salary Status:")
print(df)


# ==========================================
# 21. FIND UNIQUE VALUES
# ==========================================

print("\n38. Unique Departments:")
print(df["Department"].unique())

print("\n39. Number of Unique Departments:")
print(df["Department"].nunique())


# ==========================================
# 22. CHECK DATAFRAME SIZE
# ==========================================

print("\n40. Total number of elements:")
print(df.size)

print("\n41. Total rows:")
print(len(df))


print("\n===== PANDAS BASICS COMPLETED =====")