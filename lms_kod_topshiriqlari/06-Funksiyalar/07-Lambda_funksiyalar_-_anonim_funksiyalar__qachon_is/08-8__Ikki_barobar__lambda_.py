import sys
ikki_barobar = lambda n: n*2
data = sys.stdin.read().split()
if data:
    print(ikki_barobar(int(data[0])))