n_line = input().split()
if not n_line:
    n = 0
else:
    n = int(n_line[0])

mapping = {}
for _ in range(n):
    row = input().split()
    if row:
        mapping[row[0]] = row[1]

q_line = input().split()
if not q_line:
    q = 0
else:
    q = int(q_line[0])

for _ in range(q):
    query = input().strip()
    if query in mapping:
        print(mapping[query])
    else:
        print("NOT_FOUND")