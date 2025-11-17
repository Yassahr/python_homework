# Write your code here.
def hello():
    print("Hello!")

def greet(name):
    return "Hello, " + name + '!'

def calculator(num_one, num_two, num_three='multiply'):
    #value of three can be any operator
    #Try/exception, must include error handlings for divide/0
        #err: "You can't divide by 0!"
        #err: "You can't multiply those values!"(strings)
    try:
      if (type(num_one) != 'int' and type(num_one) != 'int') and type(num_one) != 'float' and type(num_one) != 'float':
         raise TypeError(f"You can't {num_three} those values!")
      if num_two==0 and num_three="divide":
         raise ZeroDivisionError("You can't divide by 0!")
     
      match num_three:
        case "add": 
          return num_one + num_two
        case "subtract": 
          return num_one - num_two
        case "multiply": 
          return num_one * num_two
        case "divide": 
          return num_one / num_two
        case "modulo": 
          return num_one % num_two
        case "int_divide": 
          return num_one // num_two
        case _: 
          return "Operand not recognized."
                
    except TypeError as e:
       print(e)
    except ZeroDivisionError as e:
       print(e)

# Create a function called data_type_conversion. It takes two parameters, the value and the name of the data type requested, one of float, str, or int.
# Return the converted value.
# Error handling: The function might be called with a bad parameter. 
# For example, the caller might try to convert the string "nonsense" to a float. Catch the error that occurs in this case.
# If this error occurs, return the string You can't convert {value} into a {type}.,
# except you use the value and data type that are passed as parameters -- so again you use a formatted string.
def data_type_conversion(value, data_type):
    if type(value)==str and data_type==float:
       raise TypeError(f'You can\'t convert {value} into a {data_type}')
    try:
        match data_type:
           case "float":
              float(value)
           case "int":
              int(value)
           case "str":
              str(value)
    except TypeError as e:
       print(e)

