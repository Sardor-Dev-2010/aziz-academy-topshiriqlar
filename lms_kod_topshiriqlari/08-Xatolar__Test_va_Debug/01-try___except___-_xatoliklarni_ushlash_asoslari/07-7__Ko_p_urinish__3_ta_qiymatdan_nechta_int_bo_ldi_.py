cnt = 0
for _ in range(3):
    s = input()
    try:
        int(s)
        cnt += 1
    except ValueError:
        pass
print(cnt)
