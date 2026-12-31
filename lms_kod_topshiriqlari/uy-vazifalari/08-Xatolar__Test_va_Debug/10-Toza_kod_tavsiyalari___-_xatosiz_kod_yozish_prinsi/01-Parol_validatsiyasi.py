import sys
pw=sys.stdin.read().strip()
ok=len(pw)>=6 and any(c.isdigit() for c in pw) and any(c.isalpha() for c in pw)
print('ok' if ok else 'xato')
