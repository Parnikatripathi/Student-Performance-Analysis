
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create outputs folder if not present
os.makedirs("outputs", exist_ok=True)

# Load dataset
df = pd.read_csv("outputs/cleaned_students.csv")

# GRAPH 1: Subject Performance
subjects = ["Math", "Science", "English"]
averages = [df[s].mean() for s in subjects]

plt.figure(figsize=(8, 5))
plt.bar(subjects, averages)
plt.title("Subject Wise Average Marks")
plt.ylim(0, 100)
plt.savefig("outputs/subject_performance.png")
plt.close()

print("Graph 1 saved!")

# GRAPH 2: Top 5 Students
top5 = df.nlargest(5, "Percentage")

plt.figure(figsize=(8, 5))
plt.bar(top5["Name"], top5["Percentage"])
plt.title("Top 5 Students Performance")
plt.ylim(0, 100)
plt.savefig("outputs/top_students.png")
plt.close()

print("Graph 2 saved!")

# GRAPH 3: Gender Performance
gender_avg = df.groupby("Gender")["Percentage"].mean()

plt.figure(figsize=(8, 5))
plt.bar(gender_avg.index, gender_avg.values)
plt.title("Gender Wise Average Performance")
plt.ylim(0, 100)
plt.savefig("outputs/gender_performance.png")
plt.close()

print("Graph 3 saved!")

# GRAPH 4: Result Distribution
result_count = df["Result"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(result_count.values, labels=result_count.index,
        autopct="%1.1f%%")
plt.title("Pass and Fail Distribution")
plt.savefig("outputs/result_distribution.png")
plt.close()

print("Graph 4 saved!")

print("\nAll Graphs Generated Successfully!")
