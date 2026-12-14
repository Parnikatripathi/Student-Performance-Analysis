
import pandas as pd

# Load dataset
df = pd.read_csv("data/students.csv")

print("Original Dataset:")
print(df)

# 1. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Remove rows with missing values
df = df.dropna()

# 5. Remove extra spaces from column names
df.columns = df.columns.str.strip()

# 6. Check data types
print("\nData Types:")
print(df.dtypes)

# 7. Calculate total marks
df["Total_Marks"] = df["Math"] + df["Science"] + df["English"]

# 8. Calculate percentage
df["Percentage"] = (df["Total_Marks"] / 300) * 100

# 9. Assign result
df["Result"] = df["Percentage"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# Grade Classification

def assign_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    elif percentage >= 40:
        return "E"
    else:
        return "F"


df["Grade"] = df["Percentage"].apply(assign_grade)


# Subject-wise Pass/Fail

df["Math_Result"] = df["Math"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

df["Science_Result"] = df["Science"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

df["English_Result"] = df["English"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)


# At-Risk Students Identification

df["Student_Status"] = df.apply(
    lambda row: "At Risk"
    if row["Percentage"] < 50 or row["Attendance"] < 75
    else "Good",
    axis=1
)


# Study Hours Category

df["Study_Category"] = df["Study_Hours"].apply(
    lambda x: "Low" if x < 3
    else ("Medium" if x < 6 else "High")
)


# Advanced Analysis

print("\nGrade Distribution:")
print(df["Grade"].value_counts())

print("\nStudent Status:")
print(df["Student_Status"].value_counts())

print("\nSubject-wise Pass Rates:")

for subject in ["Math", "Science", "English"]:
    pass_rate = (df[f"{subject}_Result"] == "Pass").mean() * 100
    print(f"{subject}: {pass_rate:.2f}%")

print("\nAverage Study Hours:")
print(df["Study_Hours"].mean())

print("\nAverage Attendance:")
print(df["Attendance"].mean())

print("\nStudy Hours vs Percentage Correlation:")
print(df["Study_Hours"].corr(df["Percentage"]))

print("\nAttendance vs Percentage Correlation:")
print(df["Attendance"].corr(df["Percentage"]))

print("\nAt-Risk Students:")
print(
    df[df["Student_Status"] == "At Risk"][
        ["Student_ID", "Name", "Percentage", "Attendance"]
    ]
)


# Display cleaned dataset
print("\nCleaned Dataset:")
print(df)

# Save cleaned dataset
df.to_csv("outputs/cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully!")
