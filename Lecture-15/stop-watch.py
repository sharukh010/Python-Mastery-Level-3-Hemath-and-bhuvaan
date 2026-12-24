import time
import math  
import os 
def start_timer(): 
    ideal = time.time()
    seconds = 0 
    minutes = 0 
    while True: 
        seconds =(math.floor(time.time()-ideal))
        print(f"{minutes}M:{seconds}S")
        if seconds == 60: 
            ideal = time.time() 
            minutes += 1 
        os.system("cls")
# H.W create a function which runs the timer for given number of minutes
start_timer()
# ideal = 0 
# ideal = 10 
# ideal = 20 