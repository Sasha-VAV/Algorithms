class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.counter = n
        self.n = n
        self.discount = (100 - discount) / 100
        self.prices = {product_id: price for product_id, price in zip(products, prices)}

    def getBill(self, products: list[int], amounts: list[int]) -> float:
        bill = sum(self.prices[product] * amount for product, amount in zip(products, amounts))
        self.counter -= 1
        if self.counter == 0:
            bill *= self.discount
            self.counter = self.n
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)