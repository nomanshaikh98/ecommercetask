import csv
from datetime import datetime

class order:
    discount_rate = 0

    def __init__(self):
        self.items = []

    @staticmethod
    def log(message):
        with open("log.txt","a") as file:
            file.write(f"[{datetime.now().strftime('%Y-%m-%d-%H-%M-%S')}] {message}\n")

    @staticmethod
    def log_action(func):
        def wrapper(*args, **kwargs):
            order.log(f"Executed {func.__name__}")
            return func(*args, **kwargs)
        return wrapper

    @log_action
    def add_item_by_id(self, product_id, quantity):
        with open("Products.csv", "r") as file:
            reader = csv.DictReader(file)
            found = False
            for row in reader:
                if int(row["id"]) == product_id:
                    found = True
                    name = row["name"]
                    price = float(row["price"])
                    total_price = price * quantity
                    self.items.append((name, quantity, total_price))
                    order.log(f"Added item: {name} (x{quantity}) - Total: {total_price}")
            if not found:
                order.log(f"Invalid product ID attempt: {product_id}")

    @log_action
    def calculate_total(self):
        total = sum(item[2] for item in self.items)
        if order.discount_rate > 0:
            total = total - (total * order.discount_rate / 100)
            order.log(f"Calculated total with discount: {total}")
        else:
            order.log(f"Calculated total with discount: {total}")
        return total

    @classmethod
    @log_action
    def set_discount(cls, discount_rate):
        cls.discount_rate = discount_rate
        order.log(f"Discount set to {discount_rate}%")

    @staticmethod
    @log_action
    def is_valid_product(product_id):
        with open("Products.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if int(row["id"]) == product_id:
                    return True
        order.log(f"Invalid product ID attempt: {product_id}")
        return False

if __name__ == "__main__":

        order = order ()

        order.add_item_by_id(1, 2)
        order.add_item_by_id(3, 4)
        order.add_item_by_id(5, 6)

        order.set_discount(8)

        total = order.calculate_total()
        print("Final Total:", total)

        print("Actions logged in log.txt")







