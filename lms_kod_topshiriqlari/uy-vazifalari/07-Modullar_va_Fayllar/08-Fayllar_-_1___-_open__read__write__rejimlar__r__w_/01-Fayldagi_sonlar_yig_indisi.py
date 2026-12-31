import sys
lines=sys.stdin.read().split()
n=int(lines[0]); nums=[int(x) for x in lines[1:1+n]]
f=open('sonlar.txt','w')
for x in nums: f.write(str(x)+'\n')
f.close()
f=open('sonlar.txt','r')
s=sum(int(l.strip()) for l in f)
f.close()
print(s)
