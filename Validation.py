import pandas as pd 
df = pd.read_csv("C:/Users/Admin/OneDrive/Desktop/ETL automation practise/employees.csv")
avg_salary = df.groupby('department')['salary'].mean()
print(avg_salary)
print(df)