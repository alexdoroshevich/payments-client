# payments-client

Takes a shop's payments through a bank and tries again while the bank does not answer.
Made-up example code: no real bank, no real customers, no network calls.

- `payments/checkout.py`: what the shop calls; an order is paid in two parts, a deposit now and the rest on delivery
- `payments/client.py`: sends a payment and retries it
- `payments/gateway.py`: builds the bank's request
- `payments/retry.py`: how long the client waits before each new attempt
- `payments/bank.py`: a stand-in for the bank, used by the tests

Standard library only. Run the tests with `python3 -m unittest discover -s tests -t .`
