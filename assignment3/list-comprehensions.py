# Within the assignment3 folder, create a file called list-comprehensions.py. 
    #Add code that reads the contents of ../csv/employees.csv into a list of lists using the csv module.
# Using a list comprehension, create a list of the employee names, first_name + space + last_name. 
    #The list comprehension should iterate through the items in the list read from the csv file.
    # Print the resulting list. Skip the item created for the heading of the csv file.
# Using a list comprehension, create another list from the previous list of names. 
    #This list should include only those names that contain the letter "e". Print this list.

import csv
import os
full_path = os.path.abspath('.')+'/python_homework/csv/employees.csv'


with open(full_path, 'r') as file:
    reader= csv.reader(file)
    next(reader)
    employee_names=[f"{row[1]} {row[2]}" for row in reader] 

print(employee_names)

#Only names with e
employee_names_with_e=[name for name in employee_names if 'e' in name]

print(employee_names_with_e)
