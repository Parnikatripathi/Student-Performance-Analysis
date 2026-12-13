
import pandas as pd

df = pd.read_csv("outputs/cleaned_students.csv")

with open("outputs/student_analysis_report.txt", "w") as file:

    file.write("STUDENT PERFORMANCE ANALYSIS REPORT\n")
    file.write("=" * 40 + "\n\n")

    file.write(f"Total Students: {len(df)}\n")

    file.write(
        f"Average Percentage: {df['Percentage'].mean():.2f}%\n"
    )

    file.write(
        f"Highest Percentage: {df['Percentage'].max():.2f}%\n"
    )

    file.write(
        f"Average Attendance: {df['Attendance'].mean():.2f}%\n"
    )

    file.write("\nSubject Wise Average Marks:\n")

    for subject in ["Math", "Science", "English"]:
        file.write(
            f"{subject}: {df[subject].mean():.2f}\n"
        )

    topper = df.loc[df["Percentage"].idxmax()]

    file.write(f"\nTopper: {topper['Name']}\n")
    file.write(f"Topper Percentage: {topper['Percentage']:.2f}%\n")

    file.write("\nPass/Fail Count:\n")

    file.write(df["Result"].value_counts().to_string())

print("Final Analysis Report Generated!")
