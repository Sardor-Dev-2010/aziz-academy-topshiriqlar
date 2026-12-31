import sys, time
ts=int(sys.stdin.read().strip())
print(time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(ts)))
