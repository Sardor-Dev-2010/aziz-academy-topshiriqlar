import doctest

def uniq_count(lst):
    """
    >>> uniq_count([1, 1, 2])
    2
    >>> uniq_count([])
    0
    """
    return len(set(lst))

doctest.testmod()
n = int(input())
nums = [int(input()) for _ in range(n)]
print(uniq_count(nums))
