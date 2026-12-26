import unittest

from payments.bank import Bank, BankDown
from payments.client import PaymentClient


def client(bank, waits=None):
    return PaymentClient("shop-1", bank, sleep=(waits if waits is not None else []).append)


class Pay(unittest.TestCase):
    def test_a_payment_goes_through_at_once(self):
        waits = []
        self.assertEqual(client(Bank(), waits).pay("p1", 500), "accepted")
        self.assertEqual(waits, [])

    def test_it_waits_after_each_failed_attempt(self):
        bank, waits = Bank(fails=3), []
        self.assertEqual(client(bank, waits).pay("p1", 500), "accepted")
        self.assertEqual((bank.requests, len(waits)), (4, 3))

    def test_it_gives_up_after_five_attempts(self):
        bank = Bank(fails=99)
        with self.assertRaises(BankDown):
            client(bank).pay("p1", 500)
        self.assertEqual(bank.requests, 5)

    def test_the_same_payment_is_charged_once(self):
        bank = Bank()
        client(bank).pay("p1", 500)
        client(bank).pay("p1", 900)
        self.assertEqual(bank.paid, {"p1": 500})

    def test_a_wrong_amount_is_refused(self):
        with self.assertRaises(ValueError):
            client(Bank()).pay("p1", 0)
