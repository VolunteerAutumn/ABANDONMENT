import functools

def show_arguments(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if not args and not kwargs:
            print("Function called without arguments.")
        else:
            print(f"Received arguments: args={args}, kwargs={kwargs}")
        
        return func(*args, **kwargs)
    return wrapper

@show_arguments
def test_func(a=0, b=0, name="Player"):
    return a + b

test_func(5, 10, name="Alice")
test_func(5, 10)
test_func()
