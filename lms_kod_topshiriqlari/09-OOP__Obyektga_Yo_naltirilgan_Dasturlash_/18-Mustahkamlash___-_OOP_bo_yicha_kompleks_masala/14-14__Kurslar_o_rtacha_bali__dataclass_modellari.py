import sys
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
try:
    n=int(lines[0])
    if n<0: raise ValueError
except (ValueError, IndexError):
    print('BAD'); sys.exit()
courses={}
for line in lines[1:1+n]:
    p=line.split()
    if len(p)!=3: continue
    try: ball=int(p[2])
    except ValueError: continue
    if not (0<=ball<=100): continue
    courses.setdefault(p[1], []).append(ball)
if not courses:
    print('NONE'); sys.exit()
best=None; best_avg=-1
for name, balls in courses.items():
    avg=sum(balls)//len(balls)
    if avg>best_avg: best_avg=avg; best=name
print(best, best_avg)
