# Write your code here.
def hello():
    return 'Hello!'

def greet(name):
    return f'Hello, {name}!'

def calc(num_one, num_two, num_three='multiply'):
    #value of three can be any operator
    #Try/exception, must include error handlings for divide/0
        #err: "You can't divide by 0!"
        #err: "You can't multiply those values!"(strings)
    try:
      
      if num_two==0 and num_three=="divide":
         raise ZeroDivisionError("You can't divide by 0!")
      if isinstance(num_two, int) or  isinstance(num_three, int) or isinstance(num_two, float) or  isinstance(num_three, float):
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
      else:
        raise TypeError(f'You can\'t multiply those values!')
  
    except TypeError as e:
       return 'You can\'t multiply those values!'
    except ZeroDivisionError as e:
       return "You can't divide by 0!"

# Create a function called data_type_conversion. It takes two parameters, the value and the name of the data type requested, one of float, str, or int.
# Return the converted value.
# Error handling: The function might be called with a bad parameter. 
# For example, the caller might try to convert the string "nonsense" to a float. Catch the error that occurs in this case.
# If this error occurs, return the string You can't convert {value} into a {type}.,
# except you use the value and data type that are passed as parameters -- so again you use a formatted string.
def data_type_conversion(value, data_type):
    if type(value)==str and (data_type==float or data_type==int):
       raise ValueError(f'You can\'t convert {value} into a {data_type}')
    try:
        match data_type:
           case "float":
              return float(value)
           case "int":
             return int(value)
           case "str":
              return str(value)
    except ValueError as e:
       return e

def grade(*args):
    try:
        all_value_types= all(type(num)==int for num in args)
        if not all_value_types:
            raise TypeError("Invalid data was provided")
        average=sum(args)/len(args)

        if average>=90:
            return 'A'
        elif average>=80:
            return 'B'
        elif average>70:
            return 'C'
        elif average>=60:
            return 'D'
        else:
            return 'F'
    except TypeError as e:
       return e
    
      
def repeat(word, count):
    repeatedWord = ''
    for num in range(count):
        repeatedWord += word
    return repeatedWord
    
def student_scores(positional_arg, **kwargs):
       
    if positional_arg== 'best':
        best_score=0
        student=''
        for key, value in kwargs.items():
             if value>best_score:
                  best_score=value
                  student= key
        return student

    elif positional_arg=='mean':
        num_of_scores=len(kwargs.values())
        average = sum(kwargs.values())/num_of_scores
        return average

def titleize(title):
    capitlized = []
    for index, word in enumerate(title.split()):
        if (word in ("a", "on", "an", "the", "of", "and", "is", "in") )and (index !=0 )and (index != len(title.split())-1):
            capitlized.append(word)
        else:
            capitlized.append(word.capitalize())
    print(capitlized, len(title.split()))
    return " ".join(capitlized)    

def hangman(word, guess):
    hangman_results=''
    for letter in word:
        if(guess.find(letter)!=-1):
           hangman_results+= letter
        else:
           hangman_results+= '_'

    return hangman_results

def pig_latin(word):
    if len(word.split(' '))>1:
        results=''
        for single_word in word.split(' '):
             results+=word_modifier(single_word)+" "
        return results.strip()
    else:
        return word_modifier(word)
    
    

def word_modifier(word):
        if word[0] not in ('a', 'e', 'i', 'o', 'u'):
            for letter in word:
                if letter not in ('a', 'e', 'i', 'o', 'u', 'q'):
                    word=word[1:len(word)] + word[0]
                    print("2nd if",word)
                else:
                    break
        if word.startswith('qu'):
            word= word[2:len(word)] + 'qu'
        return word + 'ay'
