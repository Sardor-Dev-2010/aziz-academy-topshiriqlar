import sys
class Motor:
    def __init__(self, quvvat): self.quvvat=quvvat
class Mashina:
    def __init__(self, nom, motor): self.nom, self.motor = nom, motor
    def malumot(self): return f'{self.nom}, {self.motor.quvvat} ot kuchi'
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
print(Mashina(lines[0], Motor(int(lines[1]))).malumot())
