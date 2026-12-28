class User:
    def __init__(self, username, age):
        self.username = username.strip()
        self.age = age

try:
    username = input().strip()
    age = int(input().strip())
    u = User(username, age)
    if not u.username or not (0 <= u.age <= 120):
        raise ValueError
    print('USER=' + u.username + ' AGE=' + str(u.age))
except (ValueError, EOFError):
    print('BAD')
