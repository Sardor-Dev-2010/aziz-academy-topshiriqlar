import time
N = 1000000
t0=time.perf_counter()
s1=0
for i in range(1,N+1): s1+=i
t1=time.perf_counter()-t0
t0=time.perf_counter()
s2=N*(N+1)//2
t2=time.perf_counter()-t0
print('sikl:', s1, round(t1,6))
print('formula:', s2, round(t2,6))
print('tezroq:', 'formula' if t2<t1 else 'sikl')
# Formula O(1) vaqt ishlaydi, sikl esa O(N) iteratsiya bajaradi.
