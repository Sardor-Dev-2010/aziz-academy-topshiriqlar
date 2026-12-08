import sys

def power(a, b):
    natija = 1
    i = 0
    while i < b:
        natija = natija * a
        i += 1
    return natija

data = sys.stdin.read().split()
if data:
    print(power(int(data[0]), int(data[1])))