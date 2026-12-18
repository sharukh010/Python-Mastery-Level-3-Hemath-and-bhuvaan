class Product: 
    def __init__(self,id,name,price,quantity):
        self.id = id 
        self.name = name 
        self.price = price 
        self.quantity = quantity

    def set_name(self,new_name): 
        self.name = new_name 

    def set_price(self,new_price): 
        self.price = new_price 

    def set_quantity(self,new_quantity): 
        self.quantity = new_quantity 

    def get_name(self): 
        return self.name 

    def get_price(self): 
        return self.price 

    def get_quantity(self): 
        return self.quantity 

    def get_id(self): 
        return self.id 

class ShoppingCart: 
    def __init__(self,products: list[Product] = []):
        self.products = products.copy()
        self.total = 0 
        if len(products) != 0:
            for product in products:  
                self.total += product.get_price() * product.get_quantity()

    def add_product(self,product: Product): 
        self.products.append(product)
        self.total += product.get_price() * product.get_quantity()