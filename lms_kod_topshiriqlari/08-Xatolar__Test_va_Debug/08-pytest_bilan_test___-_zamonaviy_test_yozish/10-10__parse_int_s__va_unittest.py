import unittest

def parse_int(s):
    return int(s)

class TestParse(unittest.TestCase):
    def test_bad(self):
        self.assertRaises(ValueError, parse_int, 'abc')
    def test_ok(self):
        self.assertEqual(parse_int('10'), 10)

s = input()
try:
    print(parse_int(s))
except ValueError:
    print('BAD')
