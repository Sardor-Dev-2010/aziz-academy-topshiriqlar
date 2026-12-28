import sys
class Stats:
    def __init__(self, avg): self.avg = avg
    @classmethod
    def from_list(cls, nums): return cls(sum(nums) // len(nums))
nums = [int(x) for x in sys.stdin.read().split()]
print(Stats.from_list(nums).avg)
