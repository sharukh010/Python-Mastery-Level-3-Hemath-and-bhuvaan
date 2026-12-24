"""
We cannot create an object of a abstract class 
If you want to implement this abstract method you should 
inherit it and then override all the abstract methods 
an abstract class can have two different types of methods 
1. conceret methods -> methods which has definition 
2. abstract methods -> methods which don't have any definition 
"""
from abc import ABC,abstractmethod 
# abc -> abstract base class 
#abstract class 
class Calculator(ABC):
    @abstractmethod 
    def add(self): 
        pass 

    @abstractmethod
    def sub(self):
        pass 

    @abstractmethod
    def mul(self): 
        pass 

    @abstractmethod
    def div(self): 
        pass 

# concrete class 
class CasioCalculator(Calculator): 
    def __init__(self,num1,num2): 
        self.num1 = num1 
        self.num2 = num2 

    def add(self): 
        return self.num1 + self.num2 

    def sub(self): 
        return self.num1 - self.num2 

    def mul(self): 
        return self.num1 * self.num2 

    def div(self): 
        if self.num2 == 0: 
            raise ZeroDivisionError("cannot divide with 0")
        else: 
            return self.num1 / self.num2 


cal = CasioCalculator(1,2)
print(cal.add())
print(cal.sub())
print(cal.mul())
print(cal.div())
