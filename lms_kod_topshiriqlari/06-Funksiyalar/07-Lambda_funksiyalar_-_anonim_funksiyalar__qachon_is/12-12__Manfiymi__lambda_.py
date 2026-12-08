import sys
manfiymi = lambda n: "Ha" if n < 0 else "Yo'q"
data = sys.stdin.read().split()
if data:
    print(manfiymi(int(data[0])))