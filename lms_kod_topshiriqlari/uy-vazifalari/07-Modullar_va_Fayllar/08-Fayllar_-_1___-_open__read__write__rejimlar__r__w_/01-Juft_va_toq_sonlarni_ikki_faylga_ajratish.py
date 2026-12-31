import sys
nums=[int(x) for x in sys.stdin.read().split()]
n=nums[0]; vals=nums[1:1+n]
f1=open('juft.txt','w'); f2=open('toq.txt','w')
for x in vals:
    (f1 if x%2==0 else f2).write(str(x)+'\n')
f1.close(); f2.close()
f1=open('juft.txt','r'); f2=open('toq.txt','r')
print(' '.join(l.strip() for l in f1))
print(' '.join(l.strip() for l in f2))
f1.close(); f2.close()
