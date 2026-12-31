import sys
class Qism:
    def __init__(self, nom, narx): self.nom, self.narx = nom, narx
class Kompyuter:
    def __init__(self): self.parts=[]
    def qoshish(self, q): self.parts.append(q)
    def jami_narx(self): return sum(q.narx for q in self.parts)
    def eng_qimmat(self): return max(self.parts, key=lambda q:q.narx)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); c=Kompyuter()
for i in range(n):
    nom,narx=lines[1+i].split(); c.qoshish(Qism(nom,int(narx)))
print('Jami:', c.jami_narx())
q=c.eng_qimmat(); print(f'Eng qimmat: {q.nom} ({q.narx})')
