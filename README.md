# payments-client

A small client that sends payments to a bank and retries when the bank is down.
Made-up example code: no real bank, no real customers, no network calls.

- `payments/retry.py`: how long the client waits before each new attempt
- `payments/client.py`: sends a payment and retries it
- `payments/bank.py`: a stand-in for the bank, used by the tests

Standard library only. Run the tests with `python3 -m unittest discover -s tests -t .`
