import sys
s=sys.stdin.read().strip()
try: v=int(s)
except ValueError: print('notogri')
else: print('son:',v)
finally: print('tekshirildi')
