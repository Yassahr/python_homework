import pandas as pd
from pathlib import Path
import numpy as np
from dateutil import parser 
#Task 1: Intro to Pandas


user_demo ={
    'Name':['Alice', 'Bob', 'Charlie'],
    'Age':[25, 30, 35],
    'City':['New York', 'Los Angeles', 'Chicago']
}

current_file_directory= Path(__file__).resolve().parents[0]

task1_data_frame= pd.DataFrame(user_demo)
print(task1_data_frame)

task1_with_salary= task1_data_frame.copy()
task1_with_salary['Salary']=[70000, 80000, 90000]
print(task1_with_salary)

task1_older= task1_with_salary.copy()
task1_older['Age']= task1_with_salary["Age"] +1
print(f'1 Task Older: {task1_older}')

#Assignment4/employee.csv created to prevent overwrite of ./employees.csv
employee_csv= f"{current_file_directory}/employee.csv"
task1_older.to_csv(employee_csv, index=False)

#Task 2: Loading CSV and JSON
task2_employees=pd.read_csv(employee_csv)
print(task2_employees)


additional_employee_json=f'{current_file_directory}/additional_employees.json'
json_employees=pd.read_json(additional_employee_json)
print(json_employees)

more_employees=pd.concat([json_employees,task2_employees], ignore_index=True)
print(more_employees)


# Task 3: Data Inspection
first_three= more_employees.head(3)
print(first_three)

last_two= more_employees.tail(2)
print(last_two)

employee_shape= more_employees.shape
print(employee_shape)

more_employees.info()

#Task 4: Data Cleaning
dirty_data_csv=f'{current_file_directory}/dirty_data.csv'

dirty_data=pd.read_csv(dirty_data_csv)
print(dirty_data)

clean_data=dirty_data.copy()

clean_data.drop_duplicates(inplace=True)

#handling age
clean_age=pd.to_numeric(clean_data['Age'], errors="coerce").fillna(np.nan)
clean_data['Age']= clean_age

#handling salary
clean_salary=pd.to_numeric(clean_data['Salary'], errors="coerce").fillna(np.nan)
clean_data['Salary']= clean_salary

median_salary= clean_data["Salary"].median()
clean_data["Salary"] = clean_data["Salary"].fillna(median_salary)

# print(clean_data)

mean_age= clean_data["Age"].mean()
clean_data["Age"] = clean_data["Age"].fillna(mean_age)

# clean_data['Hire Date']= clean_data['Hire Date'].apply(parser.parse).dt.strftime('%Y')

clean_data['Hire Date']=pd.to_datetime(clean_data['Hire Date'], format='mixed')

clean_data['Name']= clean_data['Name'].str.strip()
clean_data['Department']= clean_data['Department'].str.strip().str.upper()

print(clean_data)
