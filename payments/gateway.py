"""Builds the bank's request."""

import uuid


class Gateway:
    def __init__(self, bank):
        self.bank = bank

    def charge(self, order, cents):
        return self.bank.post({"key": uuid.uuid4().hex, "order": order, "cents": cents})
