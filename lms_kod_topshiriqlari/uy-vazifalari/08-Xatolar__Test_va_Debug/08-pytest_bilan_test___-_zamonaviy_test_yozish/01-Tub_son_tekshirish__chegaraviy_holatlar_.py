import sys
n=int(sys.stdin.read().strip())
if n<=1: print('tub emas')
else:
    prime=True
    for d in range(2,int(n**0.5)+1):
        if n%d==0: prime=False; break
    print('tub' if prime else 'tub emas')
