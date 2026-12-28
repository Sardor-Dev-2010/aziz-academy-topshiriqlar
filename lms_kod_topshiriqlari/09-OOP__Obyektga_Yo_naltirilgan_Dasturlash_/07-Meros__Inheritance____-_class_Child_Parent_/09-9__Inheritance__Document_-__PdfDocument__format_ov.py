import sys
class Document:
    def __init__(self, title): self.title = title
    def describe(self): return 'DOC:' + self.title
class PdfDocument(Document):
    def __init__(self, title, pages):
        super().__init__(title)
        self.pages = pages
    def describe(self): return 'PDF:' + self.title + ' pages=' + str(self.pages)
try:
    t = sys.stdin.read().split()
    title, pages = t[0], int(t[1])
    if not title or pages <= 0: raise ValueError
    print(PdfDocument(title, pages).describe())
except (ValueError, IndexError): print('BAD')
