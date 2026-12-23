import doctest

def add(a, b):
    """
    >>> add(1, 2)
    3
    >>> add(0, 0)
    0
    """
    return a + b

doctest.testmod()
a, b = map(int, input().split())
print(add(a, b))
