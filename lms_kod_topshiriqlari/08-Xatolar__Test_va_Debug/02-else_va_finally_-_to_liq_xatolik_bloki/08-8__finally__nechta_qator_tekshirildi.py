n = int(input())
success = 0
total = 0
for _ in range(n):
    s = input()
    try:
        int(s)
    except ValueError:
        pass
    else:
        success += 1
    finally:
        total += 1
print('success', success)
print('total', total)
