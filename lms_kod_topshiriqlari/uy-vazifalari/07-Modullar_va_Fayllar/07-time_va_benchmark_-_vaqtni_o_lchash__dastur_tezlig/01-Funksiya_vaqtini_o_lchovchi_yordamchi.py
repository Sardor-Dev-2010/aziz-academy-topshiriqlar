import time, random
def olchash(func, n):
    t0=time.perf_counter()
    func(n)
    return (time.perf_counter()-t0)*1000
def yigish(n):
    return [i for i in range(n)]
def saralash(n):
    a=[random.randint(0,n) for _ in range(n)]
    return sorted(a)
print('n\tyig(ms)\tsar(ms)')
for n in (1000,10000,100000):
    print(n, round(olchash(yigish,n),3), round(olchash(saralash,n),3), sep='\t')
