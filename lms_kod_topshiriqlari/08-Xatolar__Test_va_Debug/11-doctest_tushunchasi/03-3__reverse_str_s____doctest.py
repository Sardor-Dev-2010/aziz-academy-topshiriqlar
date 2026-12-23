import doctest

def reverse_str(s):
    """
    >>> reverse_str('abc')
    'cba'
    >>> reverse_str('a')
    'a'
    """
    return s[::-1]

doctest.testmod()
print(reverse_str(input()))
