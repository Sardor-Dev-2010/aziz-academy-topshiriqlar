import sys
n=int(sys.stdin.read().strip())
try:
    if n<=0: raise ValueError
    print(n*n)
except ValueError: print('xato')
