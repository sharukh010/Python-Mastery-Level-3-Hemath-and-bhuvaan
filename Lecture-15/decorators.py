def my_decorator(func): 
    def wrapper(): 
        print("Before calling the function..")
        func()
        print("After calling the function...")
    return wrapper


@my_decorator
def display(): 
    print("hello, Good afternoon")


def check_number(func): 
    def wrapper(*args,**kwargs): 
        if args[0] > 0: 
            return func(*args,**kwargs)
        else: 
            print("Negative numbers are not allowed...")
    return wrapper

@check_number
def is_adult(age): 
    print(age)
    if age >= 18: 
        return True 
    else: 
        return False 

# display()
# print(is_adult(18))
print(is_adult(-11))