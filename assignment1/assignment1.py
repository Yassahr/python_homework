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
      if num_two==0:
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