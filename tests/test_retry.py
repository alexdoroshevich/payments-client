import unittest

from payments.retry import MAX_ATTEMPTS, MAX_DELAY_MS, backoff_delays


class BackoffDelays(unittest.TestCase):
    def test_five_attempts_have_four_waits(self):
        self.assertEqual(MAX_ATTEMPTS, 5)
        self.assertEqual(len(backoff_delays()), 4)

    def test_one_attempt_has_no_wait(self):
        self.assertEqual(backoff_delays(attempts=1), [])

    def test_the_ceiling_doubles(self):
        for n, delay in enumerate(backoff_delays(base_ms=200)):
            self.assertTrue(0 <= delay <= 200 * 2**n)

    def test_no_wait_is_longer_than_the_limit(self):
        self.assertLessEqual(max(backoff_delays(attempts=20)), MAX_DELAY_MS)

    def test_the_same_seed_gives_the_same_delays(self):
        self.assertEqual(backoff_delays(seed=3), backoff_delays(seed=3))

    def test_the_waits_differ_from_each_other(self):
        self.assertEqual(len(set(backoff_delays())), 4)
