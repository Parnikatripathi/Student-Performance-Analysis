
import pandas as pd

# Load student dataset
df = pd.read_csv("data/students.csv")

# Display first 5 records
print("STUDENT DATA")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Check total rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())
