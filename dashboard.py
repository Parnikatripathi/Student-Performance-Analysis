
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned dataset
df = pd.read_csv("outputs/cleaned_students.csv")

os.makedirs("outputs", exist_ok=True)

# Calculate KPIs
total_students = len(df)
avg_percentage = df["Percentage"].mean()
avg_attendance = df["Attendance"].mean()
at_risk_count = (df["Student_Status"] == "At Risk").sum()

print("STUDENT PERFORMANCE DASHBOARD")
print("--------------------------------")
print("Total Students:", total_students)
print("Average Percentage:", round(avg_percentage, 2))
print("Average Attendance:", round(avg_attendance, 2))
print("At-Risk Students:", at_risk_count)

# Create dashboard
fig, axes = plt.subplots(3, 2, figsize=(15, 17))
fig.suptitle(
    "Student Performance Analysis Dashboard",
    fontsize=20,
    fontweight="bold"
)

# Chart 1: Subject-wise average marks
subjects = ["Math", "Science", "English"]
averages = [df[s].mean() for s in subjects]

axes[0, 0].bar(subjects, averages)
axes[0, 0].set_title("Subject-wise Average Marks")
axes[0, 0].set_ylabel("Average Marks")

# Chart 2: Grade distribution
grade_order = ["A", "B", "C", "D", "E", "F"]
grade_counts = df["Grade"].value_counts().reindex(
    grade_order, fill_value=0
)

axes[0, 1].bar(grade_counts.index, grade_counts.values)
axes[0, 1].set_title("Grade Distribution")
axes[0, 1].set_ylabel("Number of Students")

# Chart 3: Student status
status_counts = df["Student_Status"].value_counts()

axes[1, 0].pie(
    status_counts.values,
    labels=status_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
axes[1, 0].set_title("Student Support Status")

# Chart 4: Study category vs average percentage
study_order = ["Low", "Medium", "High"]

study_avg = df.groupby("Study_Category")[
    "Percentage"
].mean().reindex(study_order)

axes[1, 1].bar(study_avg.index, study_avg.values)
axes[1, 1].set_title("Study Category vs Average Percentage")
axes[1, 1].set_ylabel("Average Percentage")

# Chart 5: Top 10 students
top_students = df.nlargest(10, "Percentage").sort_values(
    "Percentage"
)

axes[2, 0].barh(
    top_students["Name"],
    top_students["Percentage"]
)
axes[2, 0].set_title("Top 10 Students")
axes[2, 0].set_xlabel("Percentage")

# Chart 6: Attendance vs Percentage
axes[2, 1].scatter(
    df["Attendance"],
    df["Percentage"],
    alpha=0.7
)
axes[2, 1].set_title("Attendance vs Percentage")
axes[2, 1].set_xlabel("Attendance")
axes[2, 1].set_ylabel("Percentage")

plt.tight_layout(rect=[0, 0, 1, 0.97])

plt.savefig(
    "outputs/student_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nDashboard Generated Successfully!")
