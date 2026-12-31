import unittest

def avg(lst):
    if not lst:
        return 0.0
    return sum(lst) / len(lst)

class TestAvg(unittest.TestCase):
    def test_one(self):
        self.assertEqual(avg([1, 2, 3]), 2.0)

n = int(input())
nums = [int(input()) for _ in range(n)]
print(f'{avg(nums):.2f}')
