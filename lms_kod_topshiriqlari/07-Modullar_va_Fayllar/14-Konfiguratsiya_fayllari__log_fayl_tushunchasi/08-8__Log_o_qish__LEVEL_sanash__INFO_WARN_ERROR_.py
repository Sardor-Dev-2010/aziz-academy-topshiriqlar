n = int(input())
lines = [input() for _ in range(n)]
with open('log8.txt', 'w') as f:
    for l in lines:
        f.write(l + '\n')
counts = {'INFO': 0, 'WARN': 0, 'ERROR': 0}
with open('log8.txt') as f:
    for l in f:
        lvl = l.split(':')[0].strip()
        if lvl in counts:
            counts[lvl] += 1
print('INFO', counts['INFO'])
print('WARN', counts['WARN'])
print('ERROR', counts['ERROR'])
