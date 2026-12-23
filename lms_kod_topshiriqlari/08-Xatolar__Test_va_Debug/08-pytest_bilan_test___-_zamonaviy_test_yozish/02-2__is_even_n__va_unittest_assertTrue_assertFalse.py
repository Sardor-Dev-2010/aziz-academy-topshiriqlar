import unittest

def is_even(n):
    return n % 2 == 0

class TestEven(unittest.TestCase):
    def test_true(self):
        self.assertTrue(is_even(2))
    def test_false(self):
        self.assertFalse(is_even(3))

n = int(input())
print('EVEN' if is_even(n) else 'ODD')
