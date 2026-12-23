import unittest

def add(a, b):
    return a + b

def is_even(n):
    return n % 2 == 0

def safe_div(a, b):
    if b == 0:
        raise ZeroDivisionError
    return a / b

class TestLib(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(1, 2), 3)
        self.assertEqual(add(0, 0), 0)
    def test_even(self):
        self.assertTrue(is_even(2))
        self.assertFalse(is_even(3))
    def test_div(self):
        self.assertEqual(safe_div(10, 2), 5)
        with self.assertRaises(ZeroDivisionError):
            safe_div(1, 0)

cmd = input().strip()
x = int(input())
y = int(input())
if cmd == 'ADD':
    print(add(x, y))
elif cmd == 'EVEN':
    print('EVEN' if is_even(x) else 'ODD')
elif cmd == 'DIV':
    try:
        r = safe_div(x, y)
    except ZeroDivisionError:
        print('DIV0')
    else:
        print(f'{r:.2f}')
