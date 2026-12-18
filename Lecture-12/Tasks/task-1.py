class ProductNotFound(Exception): 
    pass 

class Product: 
    id = 1 
    def __init__(self,name,price,quantity):
        self.id = Product.id 
        Product.id += 1 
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
    id = 1 
    def __init__(self,products: list[Product] = []):
        self.products = products.copy()
        self.id = ShoppingCart.id 
        ShoppingCart.id += 1 
        self.total = 0 
        if len(products) != 0:
            for product in products:  
                self.total += product.get_price() * product.get_quantity()
    def get_product(self,id: int)->Product | None:
        for product in self.products: 
            if product.get_id() == id: 
                return product 
        return None 
    def remove_product(self,id: int)->None: 
        for product in self.products: 
            if product.get_id() == id: 
                self.products.remove(product)
                return 
            
    def add_product(self,product: Product): 
        self.products.append(product)
        self.total += product.get_price() * product.get_quantity()

    def __add__(self,other): 
        if isinstance(other,ShoppingCart): 
            new_cart = ShoppingCart()
            for product in self.products: 
                new_cart.add_product(product)

            for product in other.products: 
                new_cart.add_product(product)

            return new_cart
        else: 
            raise ValueError(f"Cannot add {type(other)} to {type(self)}")

    def __sub__(self,id): 
        product = self.get_product(id)
        if product is None: 
            raise ProductNotFound(f"Product with id {id} not found..")
        else: 
            self.remove_product(id)

    def __eq__(self,other): 
        return self.total == other.total 

    def __len__(self):
        return len(self.products)

    def __gt__(self,other): 
        return self.total > other.total 

    def __str__(self): 
        result = f"""========== SHOPPING CART {self.id} =========\n"""
        for i in range(len(self.products)): 
            p = f"{i+1}.{self.products[i].get_name()} - ${self.products[i].get_price()} x {self.products[i].get_quantity()}\n"
            result += p 
        result += f"Total: ${self.total}"
        return result 


p1 = Product("soap",1,1)
p2 = Product("brush",2,1)
p3 = Product("tooth paste",3,1)
sc = ShoppingCart([p1,p2,p3])
print(sc)