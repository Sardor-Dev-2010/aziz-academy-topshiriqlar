import unittest

def reverse_str(s):
    return s[::-1]

class TestRev(unittest.TestCase):
    def test_one(self):
        self.assertEqual(reverse_str('abc'), 'cba')

s = input()
print(reverse_str(s))
