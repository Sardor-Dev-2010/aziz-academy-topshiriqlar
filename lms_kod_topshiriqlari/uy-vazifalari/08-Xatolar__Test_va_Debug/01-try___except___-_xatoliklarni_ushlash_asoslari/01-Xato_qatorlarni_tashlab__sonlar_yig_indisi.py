import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); ok=[]
for x in lines[1:1+n]:
    try: ok.append(int(x.strip()))
    except ValueError: pass
print(len(ok)); print(sum(ok))
