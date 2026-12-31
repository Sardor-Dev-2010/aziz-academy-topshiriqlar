import sys
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
items=lines[0].split(); i=int(lines[1])
try: print(items[i])
except IndexError: print('indeks chegaradan tashqarida')
