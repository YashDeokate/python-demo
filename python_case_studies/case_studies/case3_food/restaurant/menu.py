# Q1 - MenuItem class
class MenuItem:
    def __init__(self, item_id, name, price):
        self.item_id = item_id
        self.name = name
        self.set_price(price)

    # Q3 - getter / setter
    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price <= 0:
            raise ValueError("Price must be greater than 0")
        self.__price = price

    # Q2 - display
    def display(self):
        print(f"{self.item_id}. {self.name:<18} Rs. {self.__price}")
