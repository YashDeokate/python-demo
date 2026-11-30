# Case Study 3 - Online Food Ordering
import asyncio
import threading
import time
from restaurant import MenuItem, Order, ItemNotFoundError     # Q8 - package import


# Q5 - composition: Restaurant HAS MenuItems and Orders
class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = {}
        self.orders = []

    def add_menu_item(self, item):
        self.menu[item.item_id] = item

    def get_item(self, item_id):
        if item_id not in self.menu:
            raise ItemNotFoundError(f"Item {item_id} not on menu")   # Q6
        return self.menu[item_id]

    def place_order(self, order):
        self.orders.append(order)

    def show_menu(self):
        print(f"\n--- {self.name} Menu ---")
        for item in self.menu.values():
            item.display()


# Q9 - asyncio: dishes prepared concurrently
async def prepare_dish(name, seconds):
    print(f"Started cooking {name}")
    await asyncio.sleep(seconds)
    print(f"{name} is ready ({seconds}s)")


async def kitchen(order):
    tasks = [prepare_dish(item.name, i + 1) for i, (item, qty) in enumerate(order.items)]
    await asyncio.gather(*tasks)


# Q10 - bill generated in a separate thread
def generate_bill(order):
    time.sleep(1)
    print(order.bill())


# ---------------- Main ----------------
r = Restaurant("Pune Bites")
r.add_menu_item(MenuItem(1, "Paneer Tikka", 250))
r.add_menu_item(MenuItem(2, "Veg Biryani", 200))
r.add_menu_item(MenuItem(3, "Masala Dosa", 120))
r.show_menu()

# Q6 - exception handling
try:
    MenuItem(4, "Free Water", 0)
except ValueError as e:
    print("Error:", e)

order = Order("Rahul")
try:
    order.add_item(r.get_item(1), 2)
    order.add_item(r.get_item(3), 1)
    order.add_item(r.get_item(2), 1)
    order.add_item(r.get_item(9), 1)           # not on menu
except ItemNotFoundError as e:
    print("Error:", e)

try:
    order.add_item(r.get_item(2), 0)           # invalid quantity
except ValueError as e:
    print("Error:", e)

r.place_order(order)
Order("Priya")                                 # second order, to show counter
print("Total orders placed:", Order.total_orders())    # Q7

print("\nKitchen:")
asyncio.run(kitchen(order))                    # Q9

bill_thread = threading.Thread(target=generate_bill, args=(order,))
bill_thread.start()
print("\nPreparing your bill...")              # main thread keeps running
bill_thread.join()
