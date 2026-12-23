n = int(input())
try:
    if n % 2 != 0:
        raise ValueError
    print('EVEN')
except ValueError:
    print('ODD')
