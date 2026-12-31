import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); items=lines[1:1+n]
f=open('log.txt','w'); f.write(items[0]+'\n'); f.close()
for x in items[1:]:
    f=open('log.txt','a'); f.write(x+'\n'); f.close()
f=open('log.txt','r'); cnt=len(f.readlines()); f.close()
print(cnt)
