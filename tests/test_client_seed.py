from payments.bank import BankDown
from payments.client import PaymentClient


class AlwaysDownBank:
    def charge(self, payment_id, cents):
        raise BankDown()


def collect_waits(client_id):
    waits = []
    client = PaymentClient(client_id, AlwaysDownBank(), sleep=waits.append)
    try:
        client.pay("p1", 100)
    except BankDown:
        pass
    return waits


def test_different_clients_wait_differently():
    assert collect_waits("client-a") != collect_waits("client-b")


def test_the_same_client_waits_the_same():
    assert collect_waits("client-a") == collect_waits("client-a")


def test_a_client_still_makes_four_waits():
    assert len(collect_waits("client-a")) == 4
