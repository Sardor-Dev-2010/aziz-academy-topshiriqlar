debug = input().strip() == 'true'
msg = input()
with open('cfg10.txt', 'w') as f:
    f.write('debug=' + ('true' if debug else 'false') + '\n')
lvl = 'INFO' if debug else 'WARN'
with open('log10.txt', 'w') as f:
    f.write(lvl + ': ' + msg + '\n')
with open('log10.txt') as f:
    first = f.readline()
print(first.split(':')[0].strip())
