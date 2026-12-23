import unittest

def safe_div(a, b):
    if b == 0:
        raise ZeroDivisionError
    return a / b

class TestDiv(unittest.TestCase):
    def test_raises(self):
        self.assertRaises(ZeroDivisionError, safe_div, 1, 0)
    def test_ok(self):
        self.assertEqual(safe_div(10, 2), 5.0)

a, b = map(int, input().split())
try:
    r = safe_div(a, b)
except ZeroDivisionError:
    print('DIV0')
else:
    print(f'{r:.2f}')
