
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("outputs/cleaned_students.csv")

# Calculate KPIs
total_students = len(df)
average_percentage = df["Percentage"].mean()
highest_percentage = df["Percentage"].max()
average_attendance = df["Attendance"].mean()

pass_students = (df["Result"] == "Pass").sum()
fail_students = (df["Result"] == "Fail").sum()

print("\n========== STUDENT PERFORMANCE DASHBOARD ==========")

print("Total Students:", total_students)
print("Average Percentage:", round(average_percentage, 2))
print("Highest Percentage:", round(highest_percentage, 2))
print("Average Attendance:", round(average_attendance, 2), "%")
print("Pass Students:", pass_students)
print("Fail Students:", fail_students)

# Subject wise performance
subjects = ["Math", "Science", "English"]
averages = [df[s].mean() for s in subjects]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Chart 1
axes[0, 0].bar(subjects, averages)
axes[0, 0].set_title("Subject Average Marks")

# Chart 2
top5 = df.nlargest(5, "Percentage")
axes[0, 1].bar(top5["Name"], top5["Percentage"])
axes[0, 1].set_title("Top 5 Students")

# Chart 3
gender_avg = df.groupby("Gender")["Percentage"].mean()
axes[1, 0].bar(gender_avg.index, gender_avg.values)
axes[1, 0].set_title("Gender Wise Performance")

# Chart 4
result_count = df["Result"].value_counts()
axes[1, 1].pie(
    result_count.values,
    labels=result_count.index,
    autopct="%1.1f%%"
)
axes[1, 1].set_title("Pass Fail Distribution")

plt.suptitle("Student Performance Analysis Dashboard")
plt.tight_layout()

plt.savefig("outputs/student_dashboard.png")
plt.show()

print("\nDashboard Created Successfully!")
