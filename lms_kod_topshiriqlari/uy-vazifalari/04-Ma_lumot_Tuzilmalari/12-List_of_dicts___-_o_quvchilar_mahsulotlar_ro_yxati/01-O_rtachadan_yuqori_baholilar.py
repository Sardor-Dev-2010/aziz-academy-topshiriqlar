n = int(input())
students = []
for _ in range(n):
    p = input().split()
    students.append({'name': p[0], 'score': int(p[1])})
total = 0
for s in students:
    total += s['score']
avg = total / n
for s in students:
    if s['score'] > avg:
        print(s['name'])