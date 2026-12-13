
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

conn.close()
