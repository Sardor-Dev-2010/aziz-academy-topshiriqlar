import doctest

def max_of_two(a, b):
    """
    >>> max_of_two(1, 2)
    2
    >>> max_of_two(5, 3)
    5
    """
    return a if a >= b else b

doctest.testmod()
a, b = map(int, input().split())
print(max_of_two(a, b))
