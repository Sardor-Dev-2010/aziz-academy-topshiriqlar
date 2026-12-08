def tub_mi(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i = i + 1
    return True

n = int(input())
if tub_mi(n):
    print("Ha")
else:
    print("Yo'q")