import sys
class Talaba:
    def __init__(self, ism, ball): self.ism, self.ball = ism, ball
    def __lt__(self, other):
        if self.ball!=other.ball: return self.ball>other.ball
        return self.ism<other.ism
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); st=[]
for i in range(n):
    ism,ball=lines[1+i].split(); st.append(Talaba(ism,int(ball)))
for s in sorted(st): print(f'{s.ism}: {s.ball}')
