class CinemaBar:
    def __init__(self, name):
        self.name = name

    @staticmethod
    def sell_product(customer, product):
        print(f"Cinema bar sold {product} to {customer.name}")
