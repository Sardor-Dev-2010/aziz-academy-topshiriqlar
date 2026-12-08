def yigindi(sonlar):
    return sum(sonlar)

def kopaytma(sonlar):
    res = 1
    for s in sonlar:
        res *= s
    return res

sonlar = list(map(int, input().split()))
print(yigindi(sonlar))
print(kopaytma(sonlar))