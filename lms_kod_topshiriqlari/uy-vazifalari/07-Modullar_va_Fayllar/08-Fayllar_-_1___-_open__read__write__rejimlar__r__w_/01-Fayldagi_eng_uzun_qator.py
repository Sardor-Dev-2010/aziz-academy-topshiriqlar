import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); items=lines[1:1+n]
f=open('matn.txt','w')
for x in items: f.write(x+'\n')
f.close()
f=open('matn.txt','r')
best=max((l.rstrip('\n') for l in f), key=len)
f.close()
print(best)
