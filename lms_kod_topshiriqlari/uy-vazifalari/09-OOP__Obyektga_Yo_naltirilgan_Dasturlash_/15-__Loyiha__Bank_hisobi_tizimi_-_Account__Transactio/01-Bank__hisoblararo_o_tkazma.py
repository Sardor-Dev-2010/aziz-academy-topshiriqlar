import sys
class Bank:
    def __init__(self): self.accounts={}
    def open(self, acc_id, balance): self.accounts[acc_id]=balance
    def transfer(self, src, dst, amount):
        if self.accounts.get(src,0)>=amount:
            self.accounts[src]-=amount
            self.accounts[dst]=self.accounts.get(dst,0)+amount
    def balance(self, acc_id): return self.accounts[acc_id]
b=Bank()
for line in sys.stdin.read().splitlines():
    line=line.strip()
    if line=='STOP': break
    p=line.split()
    if p[0]=='open': b.open(p[1],int(p[2]))
    elif p[0]=='transfer': b.transfer(p[1],p[2],int(p[3]))
    else: print(b.balance(p[1]))
