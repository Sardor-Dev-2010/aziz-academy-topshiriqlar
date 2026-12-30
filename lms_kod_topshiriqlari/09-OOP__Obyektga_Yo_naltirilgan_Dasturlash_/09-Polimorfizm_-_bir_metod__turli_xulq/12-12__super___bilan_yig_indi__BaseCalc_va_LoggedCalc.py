import sys
class BaseCalc:
    def add(self, a, b): return a + b
class LoggedCalc(BaseCalc):
    def add(self, a, b):
        s = super().add(a, b)
        print('SUM=' + str(s))
        return s

try:
    t = sys.stdin.read().split()
    LoggedCalc().add(int(t[0]), int(t[1]))
except (ValueError, IndexError): print('BAD')
