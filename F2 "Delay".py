import functools
from datetime import datetime

def time_logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        print(f"Start of execution '{func.__name__}': {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        result = func(*args, **kwargs)
        
        end_time = datetime.now()
        print(f"Completion of execution '{func.__name__}': {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        return result
    return wrapper

import time

@time_logger
def slow_function():
    time.sleep(2) # Imitating long work
    print("Function completed!")

slow_function()
