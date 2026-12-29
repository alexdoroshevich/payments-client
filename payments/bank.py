"""A stand-in for the bank. It drops a request that repeats an earlier idempotency key."""


class BankDown(Exception):
    """No request reached the bank."""


class BankSlow(Exception):
    """The bank did not answer in time."""


class Bank:
    def __init__(self, fails=0, slow=0):
        self.fails, self.slow = fails, slow  # the first requests it misses, then those it answers too late
        self.seen = set()
        self.statement = []  # (order, cents), one line for each time money was taken

    def post(self, request):
        if self.fails:
            self.fails -= 1
            raise BankDown
        if request["key"] not in self.seen:
            self.seen.add(request["key"])
            self.statement.append((request["order"], request["cents"]))
        if self.slow:
            self.slow -= 1
            raise BankSlow
        return "accepted"
