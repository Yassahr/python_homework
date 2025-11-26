import csv
import os

def read_employees():
    headers_dict={}
    rows_list=[]
    try: 
        with open('../csv/employees.csv','r') as file:
            employees_csv= csv.reader(file) 
            for index, row in enumerate(employees_csv):
                if index==0:
                     headers_dict['fields']=row
                else:
                    rows_list.append(row)
        headers_dict['rows']=rows_list
        return headers_dict

    except Exception as e:
        print('Error has occured')
employees= read_employees()

def column_index(header):
   return  employees["fields"].index(header)

employee_id_column=column_index("employee_id")

def first_name(row_number):
    first_name_index= column_index("first_name")

    try: 
        with open('../csv/employees.csv','r') as file:
            employees_csv= csv.reader(file) 
            for index, row in enumerate(employees_csv):
                if index==row_number:
                    return row[first_name_index]
                else:
                    Exception(f'This row does not exist in {file}')
    except Exception as e:
        print(f"Error has occured: {e}")

def employee_find(employee_id):

    def employee_match(row):
        return int(row[employee_id_column]) == employee_id
    
    matches=list(filter(employee_match, employees["rows"]))

    return matches

def employee_find_2(employee_id):
    matches= list(filter(lambda row: int(row[employee_id_column]) == employee_id, employees['rows']))
    return matches


def sort_by_last_name():
   last_name_column = column_index("last_name")
   employees["rows"].sort(key= lambda row: row[last_name_column])
   return employees["rows"]

def employee_dict(dict_row):
    employee_dict_creator=dict(zip(employees['fields'], dict_row))
    del employee_dict_creator['employee_id']
    return employee_dict_creator
   
def  all_employees_dict():
    employee_dict_by_id={}
    for row in  employees["rows"]:
        employee_dict_by_id[row[0]]=employee_dict(row)
    return employee_dict_by_id








