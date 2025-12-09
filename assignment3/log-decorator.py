import logging

logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log","a"))

def logger_decorator(func):
    def log_name(*args, **kwargs):
        function_name= func.__name__
        positional_parameters=args
        keyword_parameters=kwargs
        return_value=func(*args, **kwargs)
        logger.log(logging.INFO,f'''function:{function_name}\n
                                    positional parameters:{positional_parameters}\n
                                    keyword parameters: {keyword_parameters}\n
                                    return: {return_value}\n
                                ''')

@logger_decorator
def tester_function():
    return 'Hello, World!'

@logger_decorator
def tester_function_with_args(*args):
    return True

@logger_decorator
def tester_function_with_kwargs(**kwarg):
    return logger_decorator()

tester_function()
tester_function_with_args('a', 'b')
tester_function_with_kwargs(first_name='a',last_name='b' )