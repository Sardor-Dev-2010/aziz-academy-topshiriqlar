import sys
oxirgi_raqam = lambda n: n%10
data = sys.stdin.read().split()
if data:
    print(oxirgi_raqam(int(data[0])))