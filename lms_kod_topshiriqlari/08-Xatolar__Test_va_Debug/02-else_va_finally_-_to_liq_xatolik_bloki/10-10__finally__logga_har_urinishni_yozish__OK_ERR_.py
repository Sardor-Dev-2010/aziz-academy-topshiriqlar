n = int(input())
with open('log10.txt', 'w') as log:
    for _ in range(n):
        s = input()
        ok = False
        try:
            int(s)
            ok = True
        except ValueError:
            pass
        finally:
            log.write('OK\n' if ok else 'ERR\n')
with open('log10.txt') as log:
    err_count = sum(1 for line in log if line.strip() == 'ERR')
print(err_count)
