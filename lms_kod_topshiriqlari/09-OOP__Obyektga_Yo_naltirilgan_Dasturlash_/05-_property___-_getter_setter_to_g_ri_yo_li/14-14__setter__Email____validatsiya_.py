import sys
class Contact:
    def __init__(self): self._email = ''
    @property
    def email(self): return self._email
    @email.setter
    def email(self, v): self._email = v if '@' in v else "noto'g'ri"
c = Contact(); c.email = sys.stdin.read().strip()
print(c.email)
