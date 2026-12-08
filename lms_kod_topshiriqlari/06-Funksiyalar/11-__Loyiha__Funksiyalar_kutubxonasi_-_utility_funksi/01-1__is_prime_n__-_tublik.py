import sys

def is_prime(n):
    if n < 2:
        return "Yo'q"
    i = 2
    while i * i <= n:
        if n % i == 0:
            return "Yo'q"
        i += 1
    return "Ha"

data = sys.stdin.read().split()
if data:
    print(is_prime(int(data[0])))