import time 

def execution_timer(func): 
    def wrapper(*args,**kwargs): 
        start = time.time()
        print("Execution started...")
        s = func(*args,**kwargs)
        end = time.time()
        t = end - start 
        print(f"Execution completed in {t:.2f} seconds")
        return s 
    return wrapper 

@execution_timer
def nSum(n): 
    sum = 0 
    for i in range(1,n+1): 
        sum += i 
    return sum 

print(nSum(1000000000))