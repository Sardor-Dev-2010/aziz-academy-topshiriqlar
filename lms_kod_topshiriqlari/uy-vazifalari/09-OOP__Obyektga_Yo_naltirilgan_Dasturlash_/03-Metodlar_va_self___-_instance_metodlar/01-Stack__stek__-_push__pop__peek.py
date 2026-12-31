import sys
class Stack:
    def __init__(self): self.items=[]
    def push(self, x): self.items.append(x)
    def pop(self): return self.items.pop() if self.items else None
    def peek(self): return self.items[-1] if self.items else None
st=Stack()
for line in sys.stdin.read().splitlines():
    line=line.strip()
    if line=='STOP': break
    p=line.split()
    if p[0]=='push': st.push(p[1])
    elif p[0]=='pop':
        v=st.pop(); print(v if v is not None else "Bo'sh")
    else:
        v=st.peek(); print(v if v is not None else "Bo'sh")
