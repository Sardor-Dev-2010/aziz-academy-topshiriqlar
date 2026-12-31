import sys
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); nums=[int(x) for x in lines[1].split()]
try:
    assert n>0, 'bosh royxat'
    assert len(nums)==n, 'son mos emas'
    print(sum(nums)//n)
except AssertionError as e: print(e)
