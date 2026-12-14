"""Тесты декораторов."""

import unittest

from cookingcli.decorators import count_calls, log_calls, retry

class TestDecorators(unittest.TestCase):

    def test_count_calls(self):
        @count_calls
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(1, 4), 5)
        self.assertEqual(add.call_count, 2)

    def test_log_calls(self):
        @log_calls
        def multiply(a, b):
            return a * b

        self.assertEqual(multiply(3, 4), 12)

    def test_retry_success(self):
        attempts = {"count": 0}

        @retry(times=3)
        def unstable():
            attempts["count"] += 1
            if attempts["count"] < 2:
                raise ValueError("Ошибка")
            return "Успех"

        self.assertEqual(unstable(), "Успех")
        self.assertEqual(attempts["count"], 2)

    def test_retry_invalid_times(self):
        with self.assertRaises(ValueError):
            retry(times=0)

if __name__ == "__main__":
    unittest.main()