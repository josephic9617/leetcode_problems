class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_factor = (100 - discount) / 100
        self.customer_count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1

        total = 0.0
        for p, a in zip(product, amount):
            total += self.price_map[p] * a

        if self.customer_count % self.n == 0:
            total *= self.discount_factor

        return total