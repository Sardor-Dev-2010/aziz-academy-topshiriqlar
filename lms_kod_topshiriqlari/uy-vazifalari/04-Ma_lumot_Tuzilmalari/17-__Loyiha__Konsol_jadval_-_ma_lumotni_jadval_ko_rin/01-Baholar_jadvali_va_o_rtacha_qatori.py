N = int(input())
rows = []
for _ in range(N):
    p = input().split()
    rows.append({'name': p[0], 'score': int(p[1])})
w = len("O'rtacha")
for r in rows:
    if len(r['name']) > w:
        w = len(r['name'])
total = 0
for r in rows:
    print(r['name'].ljust(w) + str(r['score']).rjust(5))
    total += r['score']
print("O'rtacha".ljust(w) + str(total // N).rjust(5))