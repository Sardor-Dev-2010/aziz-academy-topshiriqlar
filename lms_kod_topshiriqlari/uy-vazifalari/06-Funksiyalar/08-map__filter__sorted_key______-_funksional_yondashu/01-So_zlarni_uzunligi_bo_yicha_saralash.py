sozlar = input().split()
print(*sorted(sozlar, key=lambda s: len(s)))