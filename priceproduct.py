#


class Product:
    def __init__(self, product_id, name, category, price, quantity):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = float(price)
        self.quantity = int(quantity)

    def to_list(self):
        return [self.product_id, self.name, self.category, str(self.price), str(self.quantity)]
