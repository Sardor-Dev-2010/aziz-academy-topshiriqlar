n = int(input())
students = []
for _ in range(n):
    p = input().split()
    students.append({'name': p[0], 'math': int(p[1]), 'phys': int(p[2])})
for s in students:
    print(s['name'], s['math'] + s['phys'])