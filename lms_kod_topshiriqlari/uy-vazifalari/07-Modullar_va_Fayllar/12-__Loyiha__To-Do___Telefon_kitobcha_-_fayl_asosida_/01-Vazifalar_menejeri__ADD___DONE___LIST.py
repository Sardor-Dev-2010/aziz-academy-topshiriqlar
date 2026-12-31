import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
m=int(lines[0]); tasks=[]
for line in lines[1:1+m]:
    p=line.split(None,1)
    if p[0]=='ADD': tasks.append([p[1],False])
    elif p[0]=='DONE': tasks[int(p[1])-1][1]=True
    elif p[0]=='LIST':
        for t,done in tasks: print(('[x] ' if done else '[ ] ')+t)
