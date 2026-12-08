n = int(input())
students = []
for _ in range(n):
    p = input().split()
    students.append({'name': p[0], 'age': int(p[1])})
for s in students:
    print(s['name'])