import sys

def raqam_soni(n):
    if n == 0:
        return 0
    if n < 10:
        return 1
    return 1 + raqam_soni(n // 10)

data = sys.stdin.read().split()
if data:
    print(raqam_soni(int(data[0])))