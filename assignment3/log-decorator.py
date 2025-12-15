import logging
import os
import time

directory = os.path.dirname(os.path.abspath(__file__))
full_path= directory +"/decorator.log"


logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler(full_path,"a"))

def logger_decorator(func):
    def log_name(*args, **kwargs):
        function_name= func.__name__
        positional_parameters=args
        keyword_parameters=kwargs
        return_value=func(*args, **kwargs) #variable that function reference
        timestamp=time.time()
        logger.info(f'''function:{function_name}\n
                                    {timestamp}\n
                                    positional parameters:{positional_parameters}\n
                                    keyword parameters: {keyword_parameters}\n
                                    return: {return_value}\n

                                ''')
        return return_value
    return log_name
        

@logger_decorator
def tester_function():
    return 'Hello, World!'

@logger_decorator
def tester_function_with_args(*args):
    return True

@logger_decorator
def tester_function_with_kwargs(**kwarg):
    return kwarg

tester_function()
tester_function_with_args('a', 'b')
tester_function_with_kwargs(first_name='a',last_name='b' )