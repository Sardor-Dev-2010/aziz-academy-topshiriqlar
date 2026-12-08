jami = 0

def qosh(x):
    global jami
    jami = jami + x

sonlar = list(map(int, input().split()))
for s in sonlar:
    qosh(s)
print(jami)