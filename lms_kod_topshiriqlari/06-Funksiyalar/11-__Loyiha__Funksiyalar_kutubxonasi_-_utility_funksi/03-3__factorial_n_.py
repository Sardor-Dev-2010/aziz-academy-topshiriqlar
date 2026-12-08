import sys

def factorial(n):
    natija = 1
    i = 2
    while i <= n:
        natija = natija * i
        i += 1
    return natija

data = sys.stdin.read().split()
if data:
    print(factorial(int(data[0])))