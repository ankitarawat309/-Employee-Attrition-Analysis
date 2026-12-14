import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("archive/WA_Fn-UseC_-HR-Employee-Attrition.csv")

# 1. Dataset Information
print("\n--- DATASET INFORMATION ---")
print(df.info())

# 2. Missing Values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 3. Duplicate Records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

# 4. Attrition Distribution
print("\n--- ATTRITION DISTRIBUTION ---")
print(df["Attrition"].value_counts())

# 5. Attrition Percentage
print("\n--- ATTRITION PERCENTAGE ---")
print(df["Attrition"].value_counts(normalize=True) * 100)

# Department-wise Attrition Analysis

department_attrition = df.groupby(
    "Department"
)["Attrition"].value_counts().unstack()

print("\n--- DEPARTMENT-WISE ATTRITION ---")
print(department_attrition)
department_rate = df.groupby("Department").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

department_rate["Attrition_Rate"] = (
    department_rate["Employees_Left"] /
    department_rate["Total_Employees"]
) * 100

print("\n--- DEPARTMENT ATTRITION RATE ---")
print(department_rate.sort_values(
    by="Attrition_Rate",
    ascending=False
))
# Overtime vs Attrition Analysis

overtime_analysis = pd.crosstab(
    df["OverTime"],
    df["Attrition"]
)

print("\n--- OVERTIME VS ATTRITION ---")
print(overtime_analysis)
# --- OVERTIME VS ATTRITION VISUALIZATION ---

overtime_rate = (
    df.assign(Left=df["Attrition"].eq("Yes"))
      .groupby("OverTime")["Left"]
      .mean() * 100
)

ax = overtime_rate.plot(kind="bar")

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Overtime vs Employee Attrition Rate")
plt.xlabel("Overtime")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()
# --- DEPARTMENT-WISE ATTRITION VISUALIZATION ---

ax = department_rate["Attrition_Rate"].plot(kind="bar")

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Department-wise Employee Attrition Rate")
plt.xlabel("Department")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()
# --- AGE GROUP VS ATTRITION ANALYSIS ---

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 55, 100],
    labels=["18-25", "26-35", "36-45", "46-55", "56+"]
)

age_analysis = df.groupby("Age_Group", observed=True).agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

age_analysis["Attrition_Rate"] = (
    age_analysis["Employees_Left"] /
    age_analysis["Total_Employees"]
) * 100

print("\n--- AGE GROUP VS ATTRITION ---")
print(age_analysis)


# --- AGE GROUP ATTRITION VISUALIZATION ---

ax = age_analysis["Attrition_Rate"].plot(kind="bar")

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Age Group vs Employee Attrition Rate")
plt.xlabel("Age Group")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

# --- JOB SATISFACTION VS ATTRITION ANALYSIS ---

satisfaction_analysis = df.groupby("JobSatisfaction").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

satisfaction_analysis["Attrition_Rate"] = (
    satisfaction_analysis["Employees_Left"] /
    satisfaction_analysis["Total_Employees"]
) * 100

print("\n--- JOB SATISFACTION VS ATTRITION ---")
print(satisfaction_analysis)


# --- JOB SATISFACTION ATTRITION VISUALIZATION ---

ax = satisfaction_analysis["Attrition_Rate"].plot(kind="bar")

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Job Satisfaction vs Employee Attrition Rate")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

# --- JOB SATISFACTION VS ATTRITION ANALYSIS ---

satisfaction_analysis = df.groupby("JobSatisfaction").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

satisfaction_analysis["Attrition_Rate"] = (
    satisfaction_analysis["Employees_Left"] /
    satisfaction_analysis["Total_Employees"]
) * 100

print("\n--- JOB SATISFACTION VS ATTRITION ---")
print(satisfaction_analysis)


# --- JOB SATISFACTION ATTRITION VISUALIZATION ---

ax = satisfaction_analysis["Attrition_Rate"].plot(kind="bar")

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Job Satisfaction vs Employee Attrition Rate")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()
# --- JOB ROLE VS ATTRITION ANALYSIS ---

jobrole_analysis = df.groupby("JobRole").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

jobrole_analysis["Attrition_Rate"] = (
    jobrole_analysis["Employees_Left"] /
    jobrole_analysis["Total_Employees"]
) * 100

jobrole_analysis = jobrole_analysis.sort_values(
    by="Attrition_Rate",
    ascending=False
)

print("\n--- JOB ROLE VS ATTRITION ---")
print(jobrole_analysis)


# --- JOB ROLE ATTRITION VISUALIZATION ---

ax = jobrole_analysis["Attrition_Rate"].plot(kind="bar")

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Job Role vs Employee Attrition Rate")
plt.xlabel("Job Role")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()
# --- YEARS AT COMPANY VS ATTRITION ANALYSIS ---

df["Tenure_Group"] = pd.cut(
    df["YearsAtCompany"],
    bins=[-1, 1, 5, 10, 20, 100],
    labels=["0-1 Years", "2-5 Years", "6-10 Years",
            "11-20 Years", "Above 20 Years"]
)

tenure_analysis = df.groupby("Tenure_Group", observed=True).agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

tenure_analysis["Attrition_Rate"] = (
    tenure_analysis["Employees_Left"] /
    tenure_analysis["Total_Employees"]
) * 100

print("\n--- YEARS AT COMPANY VS ATTRITION ---")
print(tenure_analysis)


# --- TENURE ATTRITION VISUALIZATION ---

ax = tenure_analysis["Attrition_Rate"].plot(kind="bar")

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=5)

plt.title("Years at Company vs Employee Attrition Rate")
plt.xlabel("Years at Company")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=20)

plt.tight_layout()
plt.show()
