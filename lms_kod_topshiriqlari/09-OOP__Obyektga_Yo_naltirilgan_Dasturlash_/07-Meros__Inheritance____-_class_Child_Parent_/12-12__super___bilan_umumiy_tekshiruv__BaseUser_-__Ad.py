import sys
class BaseUser:
    def __init__(self, username): self.username = username.strip()
class AdminUser(BaseUser):
    def __init__(self, username, level):
        super().__init__(username)
        self.level = level
    def info(self): return self.username + ' level=' + str(self.level)
try:
    t = sys.stdin.read().split()
    username, level = t[0], int(t[1])
    if not username.strip() or not (1 <= level <= 10): raise ValueError
    print(AdminUser(username, level).info())
except (ValueError, IndexError): print('BAD')
