import sys
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); res=[]; cnt=0
for line in lines[1:1+n]:
    a,b=map(int,line.split())
    try: r=a//b
    except ZeroDivisionError: res.append('xato')
    else: res.append(str(r))
    finally: cnt+=1
print(' '.join(res)); print(cnt)
