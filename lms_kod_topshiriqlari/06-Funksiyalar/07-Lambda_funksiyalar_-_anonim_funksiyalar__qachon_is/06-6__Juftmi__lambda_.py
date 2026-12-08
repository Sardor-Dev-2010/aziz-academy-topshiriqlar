import sys
juftmi = lambda n: "Ha" if n % 2 == 0 else "Yo'q"
data = sys.stdin.read().split()
if data:
    print(juftmi(int(data[0])))