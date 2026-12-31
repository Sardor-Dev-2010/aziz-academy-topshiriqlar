import sys
class Talaba:
    def __init__(self, ism, ball): self.ism, self.ball = ism, ball
class Guruh:
    def __init__(self): self.st=[]
    def qoshish(self, t): self.st.append(t)
    def ortacha(self): return sum(t.ball for t in self.st)//len(self.st)
    def eng_yaxshi(self):
        best=self.st[0]
        for t in self.st[1:]:
            if t.ball>best.ball: best=t
        return best
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); g=Guruh()
for i in range(n):
    ism,ball=lines[1+i].split(); g.qoshish(Talaba(ism,int(ball)))
print("O'rtacha:", g.ortacha())
print('Eng yaxshi:', g.eng_yaxshi().ism)
