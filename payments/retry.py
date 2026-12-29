"""How long to wait before each new attempt."""

import random

MAX_ATTEMPTS = 5
MAX_DELAY_MS = 10_000


def backoff_delays(attempts=MAX_ATTEMPTS, base_ms=200, rng=random):
    """Exponential backoff with full jitter: the ceiling doubles after every failed attempt."""
    return [rng.uniform(0, min(MAX_DELAY_MS, base_ms * 2**n)) for n in range(attempts - 1)]
