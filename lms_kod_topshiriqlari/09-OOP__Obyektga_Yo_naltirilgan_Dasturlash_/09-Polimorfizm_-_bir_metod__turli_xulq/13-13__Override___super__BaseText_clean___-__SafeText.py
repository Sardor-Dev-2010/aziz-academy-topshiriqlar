import sys
class BaseText:
    def clean(self, text): return text.strip()
class SafeText(BaseText):
    def clean(self, text):
        t = super().clean(text)
        if not t: raise ValueError
        return t

try:
    print(SafeText().clean(sys.stdin.read()))
except ValueError: print('BAD')
