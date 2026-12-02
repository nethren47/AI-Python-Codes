import os
# Experiment 8: Data Cleaning and EDA
# Using Pandas and Matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path = "experiment_8_student_performance.csv"

# Create a sample CSV if the file is not in the folder yet
if not os.path.exists(file_path):
    sample_data = pd.DataFrame({
        "Student_ID": [1, 2, 3, 4, 5, 6, 7, 8, 8],
        "Department": ["CSE", "ECE", "CSE", "MECH", "ECE", "CSE", "MECH", "ECE", "ECE"],
        "Assignment_Score": [78.0, 85.0, np.nan, 62.0, 91.0, 55.0, np.nan, 74.0, 74.0],
        "Exam_Score": [82.0, np.nan, 68.0, 58.0, 94.0, 49.0, 64.0, 76.0, 76.0]
    })
    sample_data.to_csv(file_path, index=False)

# Load CSV file
df = pd.read_csv(file_path)
print("----- ORIGINAL DATASET -----")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())
print("\nDuplicate Records:", df.duplicated().sum())

# Handle missing numerical values
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values
cat_cols = df.select_dtypes(include="object").columns
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Calculate average score
df["Average_Score"] = df[
    ["Assignment_Score", "Exam_Score"]
].mean(axis=1)

# Classify student performance
df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-1, 50, 70, 85, 100],
    labels=[
        "Needs Improvement",
        "Average",
        "Good",
        "Excellent"
    ]
)

print("\n----- CLEANED DATASET -----")
print(df.head(10))
print("\nCleaned Dataset Shape:", df.shape)

# Statistical analysis
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

# Department-wise analysis
dept_analysis = df.groupby(
    "Department"
)["Exam_Score"].mean()
print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))

# Performance distribution
print("\n----- PERFORMANCE DISTRIBUTION -----")
print(df["Performance"].value_counts())

# Visualization 1: Department-wise average score
plt.figure(figsize=(8, 5))
dept_analysis.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)
plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 2: Student performance distribution
plt.figure(figsize=(8, 5))
df["Performance"].value_counts().plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)
plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

print("\nData Cleaning and EDA Completed Successfully!")