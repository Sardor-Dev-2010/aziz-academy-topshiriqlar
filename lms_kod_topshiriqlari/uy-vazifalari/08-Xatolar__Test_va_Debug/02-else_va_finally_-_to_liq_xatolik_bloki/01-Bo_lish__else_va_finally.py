import sys
a,b=map(int,sys.stdin.read().split())
try: r=a//b
except ZeroDivisionError: print('xato')
else: print(r)
finally: print('tugadi')
