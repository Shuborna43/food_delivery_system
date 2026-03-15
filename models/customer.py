class Customer_Base:
    def __init__(self, customer_id, name):
        self.__customer_id = customer_id
        self.__name = name 
        self.cart = []

    def get_name(self):
        return self.__name
    
    def add_to_cart(self,food_item):
        self.cart.append(food_item)
    
    def calculate_bill(self):
        total_bill = 0
        for item in self.cart:
            total_bill += item.get_price()
        return total_bill 
    
class RegularCustomer(Customer_Base):
    pass

class VIPCustomer(Customer_Base):
    def calculate_bill(self):
        total_bill = super().calculate_bill()
        return total_bill * 0.85
    
class StudentCustomer(Customer_Base):
    def calculate_bill(self):
        prices = [item.get_price() for item in self.cart] 
        prices.sort()
        free_items = len(prices) // 3
        return sum(prices[free_items:])
       



        


