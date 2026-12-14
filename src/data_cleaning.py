
# HR Analytics: Employee Attrition Analysis
# Script: Data Cleaning

import pandas as pd
from pathlib import Path

# Define project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = PROJECT_DIR / "data" / "raw" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
OUTPUT_FILE = PROJECT_DIR / "data" / "processed" / "hr_employee_attrition_cleaned.csv"

# Load dataset
df = pd.read_csv(RAW_FILE)

print("Original dataset shape:", df.shape)

# Remove constant columns
columns_to_remove = ["EmployeeCount", "Over18", "StandardHours"]
df = df.drop(columns=columns_to_remove, errors="ignore")

# Remove duplicate records
df = df.drop_duplicates()

# Save cleaned dataset
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)

print("Cleaned dataset shape:", df.shape)
print("Cleaned dataset saved successfully!")
