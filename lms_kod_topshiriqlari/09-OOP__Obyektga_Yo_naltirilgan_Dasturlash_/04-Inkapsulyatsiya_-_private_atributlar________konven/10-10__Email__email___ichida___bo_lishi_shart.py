import sys
class Email:
    def __init__(self, email): self._email = email
    def set_email(self, x): self._email = x
    def get_email(self): return self._email

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    old, new = lines[0], lines[1]
    if not old or not new or '@' not in old or '@' not in new: raise ValueError
    e = Email(old)
    e.set_email(new)
    print(e.get_email())
except (ValueError, IndexError): print('BAD')
