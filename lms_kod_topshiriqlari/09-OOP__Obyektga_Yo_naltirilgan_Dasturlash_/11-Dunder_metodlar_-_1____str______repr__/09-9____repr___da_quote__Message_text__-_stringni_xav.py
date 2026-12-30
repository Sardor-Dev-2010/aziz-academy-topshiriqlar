import sys
class Message:
    def __init__(self, text): self.text = text
    def __repr__(self): return f'Message(text={repr(self.text)})'
text = sys.stdin.read().strip()
print(repr(Message(text)) if text else 'BAD')
