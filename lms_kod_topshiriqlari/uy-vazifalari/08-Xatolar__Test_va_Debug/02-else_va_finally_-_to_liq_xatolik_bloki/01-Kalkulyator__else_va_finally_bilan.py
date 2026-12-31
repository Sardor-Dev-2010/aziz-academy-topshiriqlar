import sys
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); cnt=0
for line in lines[1:1+n]:
    a,op,b=line.split()
    try:
        x,y=int(a),int(b)
        r={' + ':x+y,' - ':x-y,' * ':x*y,' / ':x//y}[' '+op+' ']
    except ValueError: print('notogri son')
    except ZeroDivisionError: print('nolga bolish')
    else: print(r)
    finally: cnt+=1
print(cnt)
