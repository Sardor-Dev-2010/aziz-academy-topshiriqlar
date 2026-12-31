import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); items=lines[1:1+n]
f=open('data.txt','w')
for x in items: f.write(x+'\n')
f.close()
f=open('data.txt','r')
out=[l.rstrip('\n') for l in f.readlines()]
f.close()
for x in out: print(x)
