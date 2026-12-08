import sys

def raqam_yig(n):
    if n == 0:
        return 0
    return n % 10 + raqam_yig(n // 10)

data = sys.stdin.read().split()
if data:
    print(raqam_yig(int(data[0])))