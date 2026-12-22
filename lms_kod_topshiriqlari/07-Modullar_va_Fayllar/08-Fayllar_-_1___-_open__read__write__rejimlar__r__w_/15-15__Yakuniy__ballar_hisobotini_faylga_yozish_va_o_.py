n = int(input())
students = []
for _ in range(n):
    parts = input().split()
    students.append((parts[0], int(parts[1])))
with open('task15.txt', 'w') as f:
    for name, score in students:
        f.write(f'{name}:{score}\n')
count = 0
total = 0
mx = None
with open('task15.txt') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        name, score = line.split(':')
        score = int(score)
        count += 1
        total += score
        mx = score if mx is None else max(mx, score)
print(count)
print(f'{total / count:.2f}' if count else '0.00')
print(mx if mx is not None else 0)
