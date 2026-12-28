import sys
class User:
    count = 0
    def __init__(self, username):
        self.username = username.strip()
        if self.username:
            User.count += 1

try:
    t = sys.stdin.read().splitlines()
    n = int(t[0].strip())
    names = [l.strip() for l in t[1:1+n]]
    if len(names) != n: raise ValueError
    ok = all(names)
    for name in names:
        User(name)
    print('COUNT=' + str(User.count) if ok else 'BAD')
except (ValueError, IndexError):
    print('BAD')
