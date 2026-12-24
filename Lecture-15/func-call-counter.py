c = 0 

def count(func):
    def wrapper():  
        global c 
        c+= 1 
        print(f"Called {c} times...")
        func() 
    return wrapper

@count
def switch_on(): 
    print("on")


switch_on()
switch_on()
switch_on()
switch_on()

