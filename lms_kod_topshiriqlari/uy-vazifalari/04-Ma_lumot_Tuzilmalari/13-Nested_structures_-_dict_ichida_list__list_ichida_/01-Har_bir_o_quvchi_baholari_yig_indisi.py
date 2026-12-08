n = int(input())
students = []
for _ in range(n):
    parts = input().split()
    scores = []
    for x in parts[1:]:
        scores.append(int(x))
    students.append({'name': parts[0], 'scores': scores})
for s in students:
    total = 0
    for x in s['scores']:
        total += x
    print(s['name'], total)