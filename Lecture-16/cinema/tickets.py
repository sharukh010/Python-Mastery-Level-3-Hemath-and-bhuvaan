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
    def calculate_price(self): 
        pass 

    @abstractmethod
    def get_type(self):
        pass 

    def __str__(self): 
        text = f"{self.get_code()} - {self.get_type()} - ${self.calculate_price()}"
        return text 

class RegularTicket(Ticket): 
    def __init__(self,row,col):
        super().__init__(row,col,10)

    def calculate_price(self):
        return self.base_price

    def get_type(self):
        return "Regular"


class PremiumTicket(Ticket): 
    def __init__(self,row,col): 
        super().__init__(row,col,10)
        self.lounge_fee = 5 

    def calculate_price(self):
        return self.base_price + self.lounge_fee

    def get_type(self): 
        return "Premium"


class SnackBenifit: 
    def __init__(self): 
        self.snack_name = "Popcorn Combo"
        self.snack_price = 8 

    def serve_snack(self): 
        print(f"Serving {self.snack_name}...")


class VIPTicket(PremiumTicket,SnackBenifit): 
    def __init__(self,row,col): 
        PremiumTicket.__init__(self,row,col)
        SnackBenifit.__init__(self)

    def calculate_price(self):
        return self.base_price + self.lounge_fee + self.snack_price

    def get_type(self):
        return "VIP"