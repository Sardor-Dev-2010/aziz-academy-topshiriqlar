import sys
d = sys.stdin.read().split()
ch = '-'
n = 10
if len(d) == 1:
    try:
        n = int(d[0])
    except ValueError:
        ch = d[0]
elif len(d) > 1:
    ch = d[0]
    n = int(d[1])
print(ch * n)