
import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv("outputs/cleaned_students.csv")

os.makedirs("outputs", exist_ok=True)

# Calculate key metrics
total_students = len(df)
average_percentage = df["Percentage"].mean()
average_attendance = df["Attendance"].mean()

topper = df.loc[df["Percentage"].idxmax()]

at_risk = (df["Student_Status"] == "At Risk").sum()
good_students = (df["Student_Status"] == "Good").sum()

subject_averages = df[
    ["Math", "Science", "English"]
].mean()

grade_distribution = df["Grade"].value_counts().sort_index()

study_analysis = df.groupby("Study_Category")[
    "Percentage"
].mean()

# Generate report
report = f"""
========================================
STUDENT PERFORMANCE ANALYSIS REPORT
========================================

1. GENERAL INFORMATION

Total Students: {total_students}
Average Percentage: {average_percentage:.2f}%
Average Attendance: {average_attendance:.2f}%

2. TOP PERFORMER

Student Name: {topper['Name']}
Percentage: {topper['Percentage']:.2f}%
Grade: {topper['Grade']}

3. SUBJECT-WISE AVERAGE MARKS

Mathematics: {subject_averages['Math']:.2f}
Science: {subject_averages['Science']:.2f}
English: {subject_averages['English']:.2f}

4. GRADE DISTRIBUTION

{grade_distribution.to_string()}

5. STUDENT SUPPORT STATUS

At-Risk Students: {at_risk}
Good Students: {good_students}

6. STUDY CATEGORY ANALYSIS

{study_analysis.round(2).to_string()}

7. FINAL OBSERVATIONS

- The dataset contains {total_students} student records.
- The highest percentage is {topper['Percentage']:.2f}%.
- {at_risk} students meet the project's At-Risk criteria.
- Average attendance is {average_attendance:.2f}%.

========================================
END OF REPORT
========================================
"""

# Save report
with open(
    "outputs/student_analysis_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

print("Analysis Report Generated Successfully!")
print(report)
