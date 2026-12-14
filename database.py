
import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("outputs/cleaned_students.csv")

# Create database connection
conn = sqlite3.connect("outputs/student_database.db")

# Store data into SQL table
df.to_sql("students", conn, if_exists="replace", index=False)

print("Database created successfully!")

# Display all student records
query = "SELECT * FROM students"

result = pd.read_sql_query(query, conn)

print("\nAll Student Records:")
print(result)

query = "SELECT * FROM students"
print(pd.read_sql_query(query, conn))

query = """
SELECT Name, Percentage
FROM students
ORDER BY Percentage DESC
LIMIT 5
"""
print(pd.read_sql_query(query, conn))

query = """
SELECT
AVG(Math) AS Average_Math,
AVG(Science) AS Average_Science,
AVG(English) AS Average_English
FROM students
"""
print(pd.read_sql_query(query, conn))

query = """
SELECT Gender, AVG(Percentage) AS Average_Percentage
FROM students
GROUP BY Gender
"""
print(pd.read_sql_query(query, conn))

query = """
SELECT Name, Percentage
FROM students
WHERE Percentage > 80
ORDER BY Percentage DESC
"""
print(pd.read_sql_query(query, conn))

query = """
SELECT Name, Attendance
FROM students
WHERE Attendance > 90
"""
print(pd.read_sql_query(query, conn))


# ADVANCED SQL ANALYSIS

# Query 7: Grade-wise student count
print("\n7. Grade-wise Student Count")

query7 = """
SELECT Grade, COUNT(*) AS Total_Students
FROM students
GROUP BY Grade
ORDER BY Grade
"""
print(pd.read_sql_query(query7, conn))


# Query 8: At-Risk students
print("\n8. At-Risk Students")

query8 = """
SELECT Student_ID, Name, Percentage, Attendance
FROM students
WHERE Student_Status = 'At Risk'
ORDER BY Percentage ASC
"""
print(pd.read_sql_query(query8, conn))


# Query 9: Study Category Analysis
print("\n9. Study Category Analysis")

query9 = """
SELECT Study_Category,
       COUNT(*) AS Total_Students,
       ROUND(AVG(Percentage), 2) AS Average_Percentage
FROM students
GROUP BY Study_Category
ORDER BY Average_Percentage DESC
"""
print(pd.read_sql_query(query9, conn))


# Query 10: Gender-wise performance
print("\n10. Gender-wise Performance")

query10 = """
SELECT Gender,
       COUNT(*) AS Total_Students,
       ROUND(AVG(Percentage), 2) AS Average_Percentage
FROM students
GROUP BY Gender
"""
print(pd.read_sql_query(query10, conn))


# Query 11: Subject-wise average marks
print("\n11. Subject-wise Average Marks")

query11 = """
SELECT
    ROUND(AVG(Math), 2) AS Average_Math,
    ROUND(AVG(Science), 2) AS Average_Science,
    ROUND(AVG(English), 2) AS Average_English
FROM students
"""
print(pd.read_sql_query(query11, conn))


# Query 12: Top 10 students
print("\n12. Top 10 Students")

query12 = """
SELECT Name, Total_Marks, Percentage, Grade
FROM students
ORDER BY Percentage DESC
LIMIT 10
"""
print(pd.read_sql_query(query12, conn))

conn.close()
