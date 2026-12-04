import functools

def multiply_result(n):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return result * n
        return wrapper
    return decorator

@multiply_result(3)
def get_number():
    return 5

@multiply_result(10)
def add_numbers(a, b):
    return a + b

print(f"Результат 1: {get_number()}")
print(f"Результат 2: {add_numbers(2, 4)}")
