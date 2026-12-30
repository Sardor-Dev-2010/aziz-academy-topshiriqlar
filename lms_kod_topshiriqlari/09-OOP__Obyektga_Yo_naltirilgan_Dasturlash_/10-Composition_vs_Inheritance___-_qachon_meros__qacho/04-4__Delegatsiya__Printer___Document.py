import sys
class Document:
    def __init__(self, text): self.text = text
class Printer:
    def print_doc(self, doc): return doc.text.upper()
print(Printer().print_doc(Document(sys.stdin.read().strip())))
