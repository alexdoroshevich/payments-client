"""Sends a payment and tries again while the bank is down."""

import time
import zlib

from payments.bank import BankDown
from payments.retry import backoff_delays


class PaymentClient:
    def __init__(self, client_id, bank, sleep=time.sleep):
        self.client_id = client_id
        self.bank = bank
        self.sleep = sleep

    def pay(self, payment_id, cents):
        if cents <= 0:
            raise ValueError("the amount must be positive")
        seed = zlib.crc32(str(self.client_id).encode("utf-8"))
        for delay_ms in backoff_delays(seed=seed):
            try:
                return self.bank.charge(payment_id, cents)
            except BankDown:
                self.sleep(delay_ms / 1000)
        return self.bank.charge(payment_id, cents)  # the last attempt: its error goes to the caller
