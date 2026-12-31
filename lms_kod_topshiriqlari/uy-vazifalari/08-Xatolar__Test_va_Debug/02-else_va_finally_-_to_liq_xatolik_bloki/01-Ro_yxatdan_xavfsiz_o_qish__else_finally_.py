import sys
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
items=lines[0].split(); i=int(lines[1])
try: v=items[i]
except IndexError: print('chegaradan tashqarida')
else: print('element:',v)
finally: print('qidiruv tugadi')
