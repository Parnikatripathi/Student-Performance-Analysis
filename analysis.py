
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

# Display cleaned dataset
print("\nCleaned Dataset:")
print(df)

# Save cleaned dataset
df.to_csv("outputs/cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully!")
