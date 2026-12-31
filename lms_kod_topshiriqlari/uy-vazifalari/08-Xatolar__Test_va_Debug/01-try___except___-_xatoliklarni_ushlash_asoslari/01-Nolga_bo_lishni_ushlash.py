import sys
a,b=map(int,sys.stdin.read().split())
try: print(a//b)
except ZeroDivisionError: print('nolga bolib bolmaydi')
