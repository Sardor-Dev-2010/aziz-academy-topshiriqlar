import sys, time
t1,t2=map(int,sys.stdin.read().split())
print(time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(t1)))
print(time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(t2)))
d=abs(t2-t1)
print(f'{d//86400}d {d%86400//3600:02d}:{d%3600//60:02d}:{d%60:02d}')
