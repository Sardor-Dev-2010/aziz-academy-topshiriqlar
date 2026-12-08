import sys

def teskari(s):
    if len(s) == 1:
        return s
    return teskari(s[1:]) + s[0]

data = sys.stdin.read().split()
if data:
    print(teskari(data[0]))