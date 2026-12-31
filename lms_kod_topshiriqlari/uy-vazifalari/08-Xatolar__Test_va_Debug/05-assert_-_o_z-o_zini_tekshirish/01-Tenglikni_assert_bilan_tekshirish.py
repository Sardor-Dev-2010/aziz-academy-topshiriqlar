import sys
a,b=map(int,sys.stdin.read().split())
try:
    assert a==b, 'teng emas'
    print('teng')
except AssertionError as e: print(e)
