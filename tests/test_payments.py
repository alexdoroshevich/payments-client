import unittest

from payments.bank import Bank, BankDown
from payments.checkout import Checkout
from payments.client import PaymentClient
from payments.gateway import Gateway


def client(bank):
    return PaymentClient(Gateway(bank), sleep=lambda s: None)


class Pay(unittest.TestCase):
    def test_a_payment_goes_through(self):
        bank = Bank()
        self.assertEqual(client(bank).pay("o1", 500), "accepted")
        self.assertEqual(bank.statement, [("o1", 500)])

    def test_it_tries_again_while_the_bank_is_down(self):
        bank = Bank(fails=3)
        self.assertEqual(client(bank).pay("o1", 500), "accepted")
        self.assertEqual(bank.statement, [("o1", 500)])

    def test_it_gives_up_after_five_attempts(self):
        with self.assertRaises(BankDown):
            client(Bank(fails=5)).pay("o1", 500)

    def test_an_order_is_paid_in_two_equal_parts(self):
        bank = Bank()
        shop = Checkout(client(bank))
        shop.deposit("o1", 1000)
        shop.rest("o1", 1000)
        self.assertEqual(bank.statement, [("o1", 500), ("o1", 500)])

    def test_a_wrong_amount_is_refused(self):
        with self.assertRaises(ValueError):
            client(Bank()).pay("o1", 0)
