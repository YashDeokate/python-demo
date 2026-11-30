class ItemNotFoundError(Exception):
    pass


# Q4 - Order class with business logic
class Order:
    order_count = 0                            # Q7 - class variable
    GST = 0.05

    def __init__(self, customer):
        self.customer = customer
        self.items = []                        # list of (MenuItem, qty)
        Order.increment_count()
        self.order_no = Order.order_count

    # Q7 - class method
    @classmethod
    def increment_count(cls):
        cls.order_count += 1

    @classmethod
    def total_orders(cls):
        return cls.order_count

    def add_item(self, item, qty):
        if qty <= 0:
            raise ValueError("Quantity must be at least 1")    # Q6
        self.items.append((item, qty))

    def calculate_total(self):
        subtotal = sum(item.get_price() * qty for item, qty in self.items)
        return subtotal + subtotal * Order.GST

    def bill(self):
        lines = [f"\n===== Bill: Order #{self.order_no} ({self.customer}) ====="]
        for item, qty in self.items:
            lines.append(f"{item.name:<18} x{qty}  Rs. {item.get_price() * qty}")
        lines.append(f"Total (incl. 5% GST): Rs. {self.calculate_total():.2f}")
        return "\n".join(lines)
