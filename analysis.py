# ============================
# EMPLOYEE SALARY ANALYSIS
# Author: Omowonuola
# ==========================
# --------IMPORT LIBRARIES-----------
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# ===========================
# LOAD DATASET
# ===========================
data_path = os.path.join(
    os.path.dirname(__file__),
    "data",
    "employee_data.csv"
)
df = pd.read_csv(data_path)
print("Dataset head:")
print(df.head())
print("Dataset info:")
df.info()
print("Dataset shape:")
print(df.shape)
# Fill missing numerical values with the column mean
print("\nMissing Values:")
print(df.isnull().sum(

))
for column in ["Salary", "Experience", "Rating"]:
    df[column] = df[column].fillna(df[column].mean())
    print(df[column])
# ==========================
# FUNCTIONS
# ==========================
def get_salary_Level(salary):
    if salary >= 450000:
        return "High"
    elif 350000 <= salary <= 449999:
        return "Medium"
    else:
        return "Low"
df["Salary_Level"] = df["Salary"].apply(get_salary_Level)
print(df["Salary_Level"])

print("High salary employees:" ,df["Salary"].max())
print("Low salary employees:" ,df["Salary"].min())
print("\nAverage salary employees:" ,df["Salary"].mean())
print("\nTech department employees:")
print(df[df["Department"] == "Tech"])
print("Employees with rating above 4.5:")
print(df[df["Rating"] > 4.5])
print("Department with average total salary by department:")

avg_salary = df.groupby("Department")["Salary"].mean()
print("\nAverage Salary by Department")
print(avg_salary)
print(f"\nHighest Paying Department: {avg_salary.idxmax()}")
print(f"Average Salary: {avg_salary.max():,.2f}")

# ==========================
# VISUALIZATION
# ==========================
def save_plot(filename):
    images_folder = os.path.join(os.path.dirname(__file__),"images")
    os.makedirs(images_folder,exist_ok=True)
    plt.tight_layout()
    plt.savefig(os.path.join(images_folder,filename))
    plt.show()  
# =======================
# BAR PLOT 
# =======================     
plt.figure(figsize=(8,5))
sns.barplot(
    data=df,
    x="Department",
    y="Salary"
)
plt.title("Average Salary by Department")
save_plot("average_salary_department.png")
# =======================
# Salary Distribution
# =======================
plt.figure(figsize=(8,5))
sns.histplot(
    data=df, 
    x="Salary",
    bins=10,
    kde=True
    )
plt.title("Salary Distribution")
save_plot("salary_distribution.png")