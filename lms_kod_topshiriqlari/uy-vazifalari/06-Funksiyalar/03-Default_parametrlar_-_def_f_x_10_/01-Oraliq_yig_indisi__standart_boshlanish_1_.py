def yigindi(oxir, boshlanish=1):
    jami = 0
    for i in range(boshlanish, oxir + 1):
        jami += i
    return jami

oxir = int(input())
boshlanish = int(input())
print(yigindi(oxir))
print(yigindi(oxir, boshlanish))