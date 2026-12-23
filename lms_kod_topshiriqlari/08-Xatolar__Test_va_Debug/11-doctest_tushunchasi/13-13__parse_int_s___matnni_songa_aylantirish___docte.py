import doctest

def parse_int(s):
    """
    >>> parse_int('10')
    10
    >>> parse_int('-5')
    -5
    """
    return int(s)

doctest.testmod()
s = input()
try:
    print(parse_int(s))
except ValueError:
    print('BAD')
