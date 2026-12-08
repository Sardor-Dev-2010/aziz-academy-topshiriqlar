N = int(input())
for _ in range(N):
    p = input().split()
    print(p[0].ljust(10) + str(int(p[1])).rjust(6))