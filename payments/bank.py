"""A stand-in for the bank: it is down for the first few requests, then it accepts."""


class BankDown(Exception):
    pass


class Bank:
    def __init__(self, fails=0):
        self.fails = fails
        self.requests = 0
        self.paid = {}

    def charge(self, payment_id, cents):
        self.requests += 1
        if self.requests <= self.fails:
            raise BankDown("the bank is not answering")
        self.paid.setdefault(payment_id, cents)  # the same payment is never charged twice
        return "accepted"
