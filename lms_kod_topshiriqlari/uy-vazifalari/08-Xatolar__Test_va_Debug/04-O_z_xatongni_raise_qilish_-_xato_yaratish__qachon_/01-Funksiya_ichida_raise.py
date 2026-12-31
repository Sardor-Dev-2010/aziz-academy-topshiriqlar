import sys
def check(x):
    if x<0: raise ValueError('manfiy son')
    return x*x
for s in sys.stdin.read().split():
    try: print(check(int(s)))
    except ValueError as e: print(e)
