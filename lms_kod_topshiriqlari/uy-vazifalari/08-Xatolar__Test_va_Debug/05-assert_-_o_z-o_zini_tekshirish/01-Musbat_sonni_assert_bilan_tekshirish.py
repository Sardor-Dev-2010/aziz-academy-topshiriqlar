import sys
n=int(sys.stdin.read().strip())
try:
    assert n>0, 'musbat emas'
    print('ok')
except AssertionError as e: print(e)
