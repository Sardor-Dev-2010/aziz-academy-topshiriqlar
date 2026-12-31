import sys
vals=[int(x) for x in sys.stdin.read().split()]
n=vals[0]; ok=0; bad=0
for g in vals[1:1+n]:
    try:
        if g<0 or g>100: raise ValueError
        ok+=1
    except ValueError: bad+=1
print(ok, bad)
