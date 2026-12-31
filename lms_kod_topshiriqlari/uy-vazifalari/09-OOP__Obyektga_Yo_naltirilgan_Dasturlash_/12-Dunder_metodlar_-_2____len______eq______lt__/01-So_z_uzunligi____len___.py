import sys
class Word:
    def __init__(self, text): self.text=text
    def __len__(self): return len(self.text)
print(len(Word(sys.stdin.read().strip())))
