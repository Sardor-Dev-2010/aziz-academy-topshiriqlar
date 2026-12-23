import doctest

def count_words(s):
    """
    >>> count_words('a b c')
    3
    >>> count_words('hello')
    1
    """
    return len(s.split())

doctest.testmod()
print(count_words(input()))
