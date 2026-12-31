import sys
class Safe:
    def __init__(self, password): self.__password=password; self.__fails=0; self.__blocked=False
    def check(self, guess):
        if self.__blocked: return 'Bloklangan'
        if guess==self.__password: return 'Togri'
        self.__fails+=1
        if self.__fails>=3:
            self.__blocked=True
            return 'Bloklandi'
        return 'Xato'
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
s=Safe(lines[0])
for g in lines[1:]:
    if g.strip()=='STOP': break
    print(s.check(g))
