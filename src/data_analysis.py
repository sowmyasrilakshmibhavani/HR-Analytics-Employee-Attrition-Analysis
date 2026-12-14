
# HR Analytics: Employee Attrition Analysis
# Script: Exploratory Data Analysis

import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "data" / "processed" / "hr_employee_attrition_cleaned.csv"

# Load cleaned dataset
df = pd.read_csv(DATA_FILE)

# 1. Dataset overview
print("\n--- Dataset Overview ---")
print("Total employees:", len(df))
print("Total columns:", len(df.columns))

# 2. Attrition distribution
print("\n--- Attrition Distribution ---")
print(df["Attrition"].value_counts())

# 3. Attrition percentage
print("\n--- Attrition Percentage ---")
print(df["Attrition"].value_counts(normalize=True) * 100)

# 4. Department-wise attrition
print("\n--- Department-wise Attrition ---")
print(pd.crosstab(df["Department"], df["Attrition"]))

# 5. Job role-wise attrition
print("\n--- Job Role-wise Attrition ---")
print(pd.crosstab(df["JobRole"], df["Attrition"]))

# 6. Average monthly income by attrition
print("\n--- Average Monthly Income ---")
print(df.groupby("Attrition")["MonthlyIncome"].mean())

# 7. Overtime and attrition
print("\n--- Overtime and Attrition ---")
print(pd.crosstab(df["OverTime"], df["Attrition"]))

# 8. Job satisfaction by attrition
print("\n--- Job Satisfaction ---")
print(df.groupby("Attrition")["JobSatisfaction"].mean())
