import time
t = int(input())
delta = int(input())
print(time.strftime('%H:%M:%S', time.gmtime(t + delta)))