from abc import ABC,abstractmethod

class Ticket(ABC):
    def __init__(self,row: int,col: int,base_price: float): 
        self.__row = row 
        self.__col = col 
        self.__base_price = base_price

    @property
    def row(self)->int:
        return self.__row

    @property
    def col(self)->int: 
        return self.__col 

    @property
    def base_price(self)->float: 
        return self.__base_price 
    
    def get_row(self): 
        return self.row 

    def get_col(self): 
        return self.col 

    def get_base_price(self):
        return self.base_price 

    def get_code(self): 
        code = f"R{self.row}C{self.col}"
        return code 

    @abstractmethod 
    def calculate_price(): 
        pass 

    @abstractmethod
    def get_type():
        pass 

    def __str__(self): 
        text = f"{self.get_code()} - {self.get_type()} - ${self.get_base_price()}"
        return text 

