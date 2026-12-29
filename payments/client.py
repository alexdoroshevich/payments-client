"""Sends a payment and tries again while the bank does not answer."""

import time

from payments.bank import BankDown, BankSlow
from payments.retry import backoff_delays


class PaymentClient:
    def __init__(self, gateway, sleep=time.sleep):
        self.gateway = gateway
        self.sleep = sleep

    def pay(self, order, cents):
        if cents <= 0:
            raise ValueError("the amount must be positive")
        for delay_ms in backoff_delays():
            try:
                return self.gateway.charge(order, cents)
            except (BankDown, BankSlow):
                self.sleep(delay_ms / 1000)
        return self.gateway.charge(order, cents)  # the last attempt: its error goes to the caller
