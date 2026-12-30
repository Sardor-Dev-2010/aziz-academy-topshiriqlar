import sys
from abc import ABC, abstractmethod
class Report(ABC):
    @abstractmethod
    def generate(self): pass
class PdfReport(Report):
    def generate(self): return 'PDF hisobot'
class HtmlReport(Report):
    def generate(self): return 'HTML hisobot'
kind = sys.stdin.read().strip()
print(PdfReport().generate() if kind == 'pdf' else HtmlReport().generate())
