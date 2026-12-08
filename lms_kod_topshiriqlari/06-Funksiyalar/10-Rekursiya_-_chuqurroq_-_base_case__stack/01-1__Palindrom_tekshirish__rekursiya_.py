import sys

def palindrom(s):
    if len(s) <= 1:
        return 'Ha'
    if s[0] != s[-1]:
        return "Yo'q"
    return palindrom(s[1:-1])

data = sys.stdin.read().split()
if data:
    print(palindrom(data[0]))