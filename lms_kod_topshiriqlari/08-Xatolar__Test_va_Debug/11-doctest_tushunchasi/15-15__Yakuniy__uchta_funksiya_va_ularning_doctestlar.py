import doctest

def add(a, b):
    """
    >>> add(1, 2)
    3
    >>> add(0, 0)
    0
    """
    return a + b

def is_palindrome(s):
    """
    >>> is_palindrome('abba')
    True
    >>> is_palindrome('abc')
    False
    """
    return s == s[::-1]

def clamp(x):
    """
    >>> clamp(-5)
    0
    >>> clamp(150)
    100
    """
    if x < 0:
        return 0
    if x > 100:
        return 100
    return x

doctest.testmod()
cmd = input().strip()
x = input()
y = input()
if cmd == 'ADD':
    print(add(int(x), int(y)))
elif cmd == 'PAL':
    print('YES' if is_palindrome(x) else 'NO')
elif cmd == 'CLAMP':
    print(clamp(int(x)))
