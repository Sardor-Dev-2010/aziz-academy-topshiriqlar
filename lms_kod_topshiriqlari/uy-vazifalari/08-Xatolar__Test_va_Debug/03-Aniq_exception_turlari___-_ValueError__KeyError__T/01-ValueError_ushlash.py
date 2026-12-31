import sys
try: print(int(sys.stdin.read().strip()))
except ValueError: print('ValueError')
