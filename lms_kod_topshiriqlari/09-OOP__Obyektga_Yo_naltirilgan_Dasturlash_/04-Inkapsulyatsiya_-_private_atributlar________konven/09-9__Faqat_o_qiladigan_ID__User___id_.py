import sys
class User:
    def __init__(self, uid): self.__id = uid
    @property
    def id(self): return self.__id

try:
    uid = int(sys.stdin.read().strip())
    if uid <= 0: raise ValueError
    print('ID=' + str(User(uid).id))
except ValueError: print('BAD')
