class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.count = 0
        
        # Map each product ID to its price for O(1) lookup
        self.price_map = {}
        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        bill = 0.0
        
        for i in range(len(product)):
            item_id = product[i]
            qty = amount[i]
            bill += self.price_map[item_id] * qty
            
        # Apply discount to every n-th customer
        if self.count % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)
            
        return bill