class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.prices=prices
        self.products=products
        self.dict1={}
        self.c=0
        for i,j in zip(products,prices):
            self.dict1[i]=j
    def getBill(self, product: list[int], amount: list[int]) -> float:
        s=0
        self.c+=1
        for i in range(len(product)):
            if product[i] in self.dict1:
                s+=self.dict1[product[i]] * amount[i]
        if self.c % self.n==0:
            return s*((100-self.discount)/100)
        return s


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)