import unittest

def uniq_count(lst):
    return len(set(lst))

class TestUniq(unittest.TestCase):
    def test_one(self):
        self.assertEqual(uniq_count([1, 1, 2]), 2)

n = int(input())
nums = [int(input()) for _ in range(n)]
print(uniq_count(nums))
