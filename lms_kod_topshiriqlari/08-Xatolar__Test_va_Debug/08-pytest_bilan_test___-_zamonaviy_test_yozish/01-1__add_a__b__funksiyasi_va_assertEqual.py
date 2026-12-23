import unittest

def add(a, b):
    return a + b

class TestAdd(unittest.TestCase):
    def test_one(self):
        self.assertEqual(add(1, 2), 3)
    def test_two(self):
        self.assertEqual(add(5, 7), 12)
    def test_three(self):
        self.assertEqual(add(0, 0), 0)

a, b = map(int, input().split())
print(add(a, b))
