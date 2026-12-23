import unittest

def sum_list(lst):
    return sum(lst)

class TestSum(unittest.TestCase):
    def test_one(self):
        self.assertEqual(sum_list([1, 2, 3]), 6)

n = int(input())
nums = [int(input()) for _ in range(n)]
print(sum_list(nums))
