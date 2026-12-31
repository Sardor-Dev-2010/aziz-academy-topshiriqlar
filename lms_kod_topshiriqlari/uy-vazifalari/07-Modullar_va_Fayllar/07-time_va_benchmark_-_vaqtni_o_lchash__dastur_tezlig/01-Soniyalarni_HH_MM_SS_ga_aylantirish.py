import sys
n=int(sys.stdin.read().strip())
h=n//3600; m=(n%3600)//60; s=n%60
print(f'{h:02d}:{m:02d}:{s:02d}')
