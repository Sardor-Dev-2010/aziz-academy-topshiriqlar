def teskari_son(n):
    res = 0
    while n > 0:
        res = res * 10 + n % 10
        n //= 10
    return res

n = int(input())
print(teskari_son(n))