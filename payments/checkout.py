"""What the shop calls: a deposit now, the rest on delivery."""


class Checkout:
    def __init__(self, client):
        self.client = client

    def deposit(self, order, total):
        return self.client.pay(order, total // 2)

    def rest(self, order, total):
        return self.client.pay(order, total - total // 2)
