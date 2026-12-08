import sys

def sanay(n):
    if n < 1:
        return ''
    keyin = sanay(n - 1)
    if keyin:
        return str(n) + ' ' + keyin
    return str(n)

data = sys.stdin.read().split()
if data:
    print(sanay(int(data[0])))