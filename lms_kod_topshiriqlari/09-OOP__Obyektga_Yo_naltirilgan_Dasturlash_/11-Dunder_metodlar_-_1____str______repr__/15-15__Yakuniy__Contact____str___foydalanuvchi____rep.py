import sys
class Contact:
    def __init__(self, name, phone): self.name, self.phone = name, phone
    def __str__(self): return f'{self.name}: {self.phone}'
    def __repr__(self): return f'Contact(name={repr(self.name)}, phone={repr(self.phone)})'
try:
    t=sys.stdin.read().split(); name, phone = t[0].strip(), t[1]
    if not name or not phone.isdigit() or not (7 <= len(phone) <= 15): raise ValueError
    c = Contact(name, phone)
    print(str(c)); print(repr(c))
except (ValueError, IndexError): print('BAD')
