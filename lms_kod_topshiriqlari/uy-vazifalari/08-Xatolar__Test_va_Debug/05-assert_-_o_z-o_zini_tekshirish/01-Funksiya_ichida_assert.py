import sys
def half(x):
    assert x%2==0, 'juft emas'
    return x//2
for s in sys.stdin.read().split():
    try: print(half(int(s)))
    except AssertionError as e: print(e)
