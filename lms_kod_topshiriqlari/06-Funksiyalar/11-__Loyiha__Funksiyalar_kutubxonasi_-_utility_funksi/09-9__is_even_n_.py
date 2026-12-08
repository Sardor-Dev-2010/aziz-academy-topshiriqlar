import sys

def is_even(n):
    if n % 2 == 0:
        return "Ha"
    return "Yo'q"

data = sys.stdin.read().split()
if data:
    print(is_even(int(data[0])))