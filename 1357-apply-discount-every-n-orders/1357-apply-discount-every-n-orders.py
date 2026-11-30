class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price = dict()
        for product, price in zip(products, prices):
            self.price[product] = price
        self.customer_id = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_id += 1
        payment = 0
        for k, v in zip(product, amount):
            payment += self.price[k] * v
        
        if self.customer_id % self.n == 0:
            payment -= payment * self.discount / 100

        return payment


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)