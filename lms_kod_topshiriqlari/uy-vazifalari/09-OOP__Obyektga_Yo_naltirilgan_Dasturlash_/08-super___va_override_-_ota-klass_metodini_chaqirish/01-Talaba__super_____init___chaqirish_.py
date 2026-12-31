import sys
class Odam:
    def __init__(self, ism): self.ism=ism
class Talaba(Odam):
    def __init__(self, ism, kurs):
        super().__init__(ism); self.kurs=kurs
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
t=Talaba(lines[0], int(lines[1]))
print(f'{t.ism}, {t.kurs}-kurs')
