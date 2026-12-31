def parse_ints(s):
    return [int(x) for x in s.split()]

def print_line(nums):
    print(" ".join(str(n * 2) for n in nums))

nums = parse_ints(input())
print_line(nums)