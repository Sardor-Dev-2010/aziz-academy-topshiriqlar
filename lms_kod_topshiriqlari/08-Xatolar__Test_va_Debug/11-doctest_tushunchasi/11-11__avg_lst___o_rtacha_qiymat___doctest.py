import doctest

def avg(lst):
    """
    >>> avg([1, 2, 3])
    2.0
    >>> avg([])
    0.0
    """
    if not lst:
        return 0.0
    return sum(lst) / len(lst)

doctest.testmod()
n = int(input())
nums = [int(input()) for _ in range(n)]
print(f'{avg(nums):.2f}')
