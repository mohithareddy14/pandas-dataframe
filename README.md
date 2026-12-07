# pandas-dataframe
# Student Performance Analysis Using Pandas

## 1. Project Overview

This project focuses on creating and exploring a Student Performance Dataset using the Python Pandas library.

A Pandas DataFrame is created using student information such as Student ID, Name, Department, Age, Marks, and Attendance.

The main purpose of this assignment is to understand how to create a DataFrame, access rows and columns, inspect dataset information, filter records, sort values, and perform basic statistical analysis.

## 2. Objective

To create a DataFrame using Pandas and perform basic data exploration operations.

The objectives are:

- Import the Pandas library.
- Create a DataFrame using student details.
- Display complete dataset records.
- Access specific rows and columns.
- Understand DataFrame structure and information.
- Generate statistical summaries.
- Filter students based on marks and department.
- Calculate average, maximum, and minimum marks.
- Sort student records.
- Perform department-wise student counting.

## 3. Dataset Description

The project uses a sample student dataset containing 10 student records and 6 columns.

| Column Name | Description |
|---|---|
| Student_ID | Unique identification number of each student |
| Name | Student name |
| Department | Student department |
| Age | Age of the student |
| Marks | Marks obtained by the student |
| Attendance | Attendance percentage |

### Dataset Records

The dataset includes students from four departments:

- CSE
- IT
- ECE
- MECH

## 4. Technologies Used

- **Programming Language:** Python
- **Library:** Pandas
- **IDE:** Visual Studio Code / Jupyter Notebook / Google Colab
- **File Format:** Python (.py) and Jupyter Notebook (.ipynb)

## 5. Tasks Performed

### Basic Tasks

1. Imported the Pandas library.
2. Created a DataFrame using student information.
3. Displayed the entire DataFrame.
4. Displayed the first 5 rows using `head()`.
5. Displayed the last 5 rows using `tail()`.
6. Displayed the first 3 rows.
7. Displayed the last 2 rows.
8. Found the number of rows and columns using `shape`.
9. Displayed column names using `columns`.
10. Displayed DataFrame information using `info()`.
11. Generated statistical information using `describe()`.
12. Displayed only Name and Marks columns.
13. Filtered students who scored more than 80 marks.
14. Calculated the average marks of all students.
15. Found the maximum and minimum marks.

### Bonus Tasks

1. Displayed students belonging to the CSE department.
2. Sorted students based on marks in descending order.
3. Identified the student who scored the highest marks.
4. Counted the number of students in each department.

## 6. Key Functions Used

| Pandas Function | Purpose |
|---|---|
| `pd.DataFrame()` | Creates a DataFrame |
| `head()` | Displays first rows |
| `tail()` | Displays last rows |
| `shape` | Returns rows and columns |
| `columns` | Displays column names |
| `info()` | Displays DataFrame information |
| `describe()` | Generates statistical summary |
| `mean()` | Calculates average |
| `max()` | Finds maximum value |
| `min()` | Finds minimum value |
| `sort_values()` | Sorts records |
| `value_counts()` | Counts unique values |
| `idxmax()` | Returns the index of the maximum value |
| `loc[]` | Accesses rows using labels |
| `max()` | Finds the highest marks |

## 7. Results and Analysis

After executing the program, the following results were obtained:

- Total Students: 10
- Total Columns: 6
- Average Marks: 75.8
- Maximum Marks: 95
- Minimum Marks: 45
- Highest Scoring Student: Anjali
- CSE Department Students: 3
- IT Department Students: 3
- ECE Department Students: 2
- MECH Department Students: 2

The analysis helps identify students based on their academic performance and understand the distribution of students across different departments.

## 8. How to Execute the Project

1. Install Python on your computer.
2. Install the Pandas library using:

   `pip install pandas`

3. Open Visual Studio Code, Jupyter Notebook, or Google Colab.
4. Create a Python file or Jupyter Notebook.
5. Copy the assignment code into the editor.
6. Execute all the code cells or run the Python file.
7. Verify the outputs for all basic and bonus tasks.

## 9. Files Included

- `Student_Performance_Analysis_Pandas.ipynb` – Jupyter Notebook containing Python code and execution outputs.
- `README.md` – Project description, objectives, tasks, functions, results, and execution instructions.

## 10. Conclusion

This project demonstrates the basic data exploration capabilities of the Pandas library.

By completing this assignment, I learned how to create DataFrames, access rows and columns, inspect dataset information, filter student records, sort values, and perform statistical calculations.

The assignment provided practical experience in handling structured data and performing basic data analysis using Python Pandas.

**Project Status:** Completed
