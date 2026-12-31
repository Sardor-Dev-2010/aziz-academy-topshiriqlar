n = int(input())
lst = [input() for _ in range(n)]
idx = int(input())
print(lst[idx] if 0 <= idx < len(lst) else 'OUT')
