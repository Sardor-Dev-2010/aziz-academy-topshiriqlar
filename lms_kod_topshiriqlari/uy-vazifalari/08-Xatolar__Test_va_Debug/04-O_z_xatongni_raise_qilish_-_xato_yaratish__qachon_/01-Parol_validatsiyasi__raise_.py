import sys
pw=sys.stdin.read().strip()
try:
    if len(pw)<6: raise ValueError('qisqa')
    if not any(c.isdigit() for c in pw): raise ValueError('raqam yoq')
    print('kuchli')
except ValueError as e: print(e)
