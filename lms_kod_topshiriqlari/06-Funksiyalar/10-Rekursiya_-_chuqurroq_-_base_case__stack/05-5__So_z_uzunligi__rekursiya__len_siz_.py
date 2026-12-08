import sys

def uzun(s):
    if s == '':
        return 0
    return 1 + uzun(s[1:])

data = sys.stdin.read().split()
if data:
    print(uzun(data[0]))