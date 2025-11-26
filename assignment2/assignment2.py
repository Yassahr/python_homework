import csv
import os
import custom_module
from datetime import datetime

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


def get_this_value():
    THISVALUE= os.environ.get("THISVALUE")
    return THISVALUE

def set_that_secret(set_that_secret):
    custom_module.set_secret(set_that_secret)
    print(custom_module.secret)



def read_minutes():

    def minutes_dictionary(file_path):
        with open(file_path, 'r') as file:
            minutes_csv = csv.reader(file)
            minutes_dict={}
            rows_list=[]

            for index,row in enumerate(minutes_csv):
                if index==0:
                    minutes_dict['fields']=row
                else:
                    rows_list.append(tuple(row))
            minutes_dict['rows']=rows_list
            return minutes_dict
      
    minutes_one_dict=minutes_dictionary('../csv/minutes1.csv')
    minutes_two_dict=minutes_dictionary('../csv/minutes2.csv')
    return minutes_one_dict, minutes_two_dict

minutes1, minutes2 =read_minutes()
print(minutes1)
print(minutes2)
        
def create_minutes_set():
   minutes_one=set(minutes1['rows'])
   minutes_two=set(minutes2['rows'])
   return minutes_one.union(minutes_two)
minutes_set=create_minutes_set()

def create_minutes_list():
    minutes_list_holder=list(minutes_set)
    return list(map(lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),minutes_list_holder))

minutes_list=create_minutes_list()
print(minutes_list)

def write_sorted_list():
    minutes_list.sort(key= lambda row: row[1])
    minutes_list_ordered=list(map(lambda row: (row[0], datetime.strftime(row[1], "%B %d, %Y")), minutes_list))
    try:
        with open('./minutes.csv', 'w', newline='') as file:
            minutes_note=csv.writer(file)
            minutes_note.writerow(minutes1['fields'])
            
            for row in minutes_list_ordered:
                minutes_note.writerow(row)
        return minutes_list_ordered

    except Exception as e:
        print(f"error{e} have occured")
