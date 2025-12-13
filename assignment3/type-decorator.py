

def type_converter(type_of_output):
    def type_converter_dec(func): #Do not understand how with dec factorys program knows the inner function is the actual decorator
        def wrapper(*args, **kwargs):
            input = func(*args, **kwargs)
            return type_of_output(input)
        return wrapper
    return type_converter_dec

@type_converter(str)
def return_int():
    return 5

@type_converter(int)
def return_string():
    return "not a number"

y = return_int()
print(type(y).__name__) # This should print "str"
try:
   y = return_string()
   print("shouldn't get here!")
except ValueError:
   print("can't convert that string to an integer!") 