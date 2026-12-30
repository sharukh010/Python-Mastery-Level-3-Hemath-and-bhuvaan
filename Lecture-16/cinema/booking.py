from exceptions import InvalidCustomerName
from tickets import RegularTicket,VIPTicket,PremiumTicket
class Booking: 
    next_id = 1 # clas variable 
    def __init__(self,name="Guest",source=None):
        if source is not None: 
            self.booking_id = source.booking_id  
            self.name = source.name 
            self.tickets = source.tickets 
        else: 
            self.booking_id = Booking.next_id 
            Booking.next_id += 1 # moving to next id 
            self.name = name 
            self.tickets = [] 

    def set_customer(self,name: str): 
        name = name.strip()
        if name == "": 
            raise InvalidCustomerName("customer name cannot be empty")
        else: 
            self.name = name 

    def add_tickets(self,*tickets): 
        tickets = list(tickets)
        self.tickets.extend(tickets)

    def remove_ticket(self,code: str): 
        for ticket in self.tickets: 
            if ticket.get_code() == code: 
                self.tickets.remove(ticket)
                return ticket 
        return None # ticket not found 

    def total(self): 
        total_price = 0 
        for ticket in self.tickets: 
            total_price += ticket.calculate_price()
        return total_price

    def __add__(self,other): 
        new_booking = Booking()
        # current booking tickets 
        new_booking.add_tickets(self.tickets)
        # add other booking tickets 
        new_booking.add_tickets(other.tickets)
        return new_booking

    def __sub__(self,code): 
        return self.remove_ticket(code)

    def __eq__(self,other): 
        return self.total() == other.total() 

    def __gt__(self,other): 
        return self.total() > other.total() 

    def __len__(self): 
        return len(self.tickets)

    def __getitem__(self, key):
        return self.tickets[key]

    def __iter__(self):
        for ticket in self.tickets: 
            yield ticket 

    def __str__(self): 
        output = f"Booking ID: {self.booking_id}\n"
        output += "=====================\n"
        for ticket in self.tickets: 
            output+=f"{ticket}\n"
        output += "--------------------\n"
        output+=f"Total: ${self.total()}\n"
        return output 


my_booking = Booking(name="Sharukh")
bhuvan_ticket = PremiumTicket(3,1)
hemanth_ticket = VIPTicket(4,1)
my_ticket = RegularTicket(1,1)
my_booking.add_tickets(bhuvan_ticket,hemanth_ticket,my_ticket)
print(my_booking)