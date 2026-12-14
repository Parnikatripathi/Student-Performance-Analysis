
import pandas as pd
import random
import os

random.seed(42)

names = [
    "Aarav", "Ananya", "Rahul", "Priya", "Rohan",
    "Simran", "Arjun", "Neha", "Vikas", "Kavya",
    "Aditya", "Isha", "Karan", "Meera", "Dev",
    "Riya", "Aman", "Sneha", "Vivek", "Pooja"
]

data = []

for i in range(1, 201):

    student_name = random.choice(names) + "_" + str(i)

    gender = random.choice(["Male", "Female"])
    age = random.randint(17, 22)

    previous_score = random.randint(40, 95)
    study_hours = round(random.uniform(1, 8), 1)
    attendance = random.randint(50, 100)

    # Study hours and previous score influence marks
    base = previous_score + (study_hours - 4) * 2

    math = max(0, min(100, round(base + random.randint(-12, 12))))
    science = max(0, min(100, round(base + random.randint(-10, 10))))
    english = max(0, min(100, round(base + random.randint(-15, 15))))

    data.append({
        "Student_ID": i,
        "Name": student_name,
        "Gender": gender,
        "Age": age,
        "Math": math,
        "Science": science,
        "English": english,
        "Attendance": attendance,
        "Study_Hours": study_hours,
        "Previous_Score": previous_score
    })

df = pd.DataFrame(data)

os.makedirs("data", exist_ok=True)

df.to_csv("data/students.csv", index=False)

print("New dataset generated successfully!")
print("Total students:", len(df))
print("\nDataset columns:")
print(df.columns.tolist())

print("\nFirst 5 records:")
print(df.head())

print("\nDataset shape:", df.shape)
