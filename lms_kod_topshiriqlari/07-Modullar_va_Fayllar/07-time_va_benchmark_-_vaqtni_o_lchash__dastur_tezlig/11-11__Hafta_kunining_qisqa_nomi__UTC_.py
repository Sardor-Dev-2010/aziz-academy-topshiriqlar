import time
t = int(input())
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
print(days[time.gmtime(t).tm_wday])