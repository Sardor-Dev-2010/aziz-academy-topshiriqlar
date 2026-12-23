import doctest

def factorial(n):
    """
    >>> factorial(5)
    120
    >>> factorial(0)
    1
    """
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r

doctest.testmod()
print(factorial(int(input())))
