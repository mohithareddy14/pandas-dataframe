import pandas as pd


# 1. Import Pandas Library
import pandas as pd

# 2. Create DataFrame using Student Data
data = {
    'Student_ID': [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010],
    'Name': ['Rahul', 'Priya', 'Arjun', 'Sneha', 'Kiran', 'Divya', 'Rohit', 'Anjali', 'Varun', 'Pooja'],
    'Department': ['CSE', 'IT', 'ECE', 'CSE', 'MECH', 'IT', 'CSE', 'ECE', 'MECH', 'IT'],
    'Age': [21, 22, 20, 21, 23, 20, 22, 21, 23, 20],
    'Marks': [85, 92, 67, 78, 55, 88, 45, 95, 72, 81],
    'Attendance': [90, 95, 80, 85, 70, 92, 65, 98, 75, 88]
}

df = pd.DataFrame(data)


# 3. Display Entire DataFrame
print("\n1. Entire DataFrame:")
print(df)


# 4. Display First 5 Rows
print("\n2. First 5 Rows:")
print(df.head())


# 5. Display Last 5 Rows
print("\n3. Last 5 Rows:")
print(df.tail())


# 6. Display First 3 Rows
print("\n4. First 3 Rows:")
print(df.head(3))


# 7. Display Last 2 Rows
print("\n5. Last 2 Rows:")
print(df.tail(2))


# 8. Find Total Number of Rows and Columns
print("\n6. Shape of DataFrame:")
print(df.shape)

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])


# 9. Display All Column Names
print("\n7. Column Names:")
print(df.columns)


# 10. Display Information About DataFrame
print("\n8. DataFrame Information:")
df.info()


# 11. Generate Statistical Information
print("\n9. Statistical Information:")
print(df.describe())


# 12. Display Only Name and Marks Columns
print("\n10. Name and Marks:")
print(df[['Name', 'Marks']])


# 13. Display Students Who Scored More Than 80 Marks
print("\n11. Students Scoring More Than 80 Marks:")
print(df[df['Marks'] > 80])


# 14. Find Average Marks
print("\n12. Average Marks:")
average_marks = df['Marks'].mean()
print(average_marks)


# 15. Find Maximum and Minimum Marks
print("\n13. Maximum Marks:")
print(df['Marks'].max())

print("\nMinimum Marks:")
print(df['Marks'].min())


# ---------------- BONUS TASKS ----------------

# Bonus 1: Display CSE Department Students
print("\n14. CSE Department Students:")
print(df[df['Department'] == 'CSE'])


# Bonus 2: Sort Students Based on Marks in Descending Order
print("\n15. Students Sorted by Marks (Descending Order):")
print(df.sort_values(by='Marks', ascending=False))


# Bonus 3: Find Student Who Scored Highest Marks
print("\n16. Highest Scoring Student:")
topper = df.loc[df['Marks'].idxmax()]
print(topper)


# Bonus 4: Count Number of Students in Each Department
print("\n17. Department-wise Student Count:")
print(df['Department'].value_counts())
