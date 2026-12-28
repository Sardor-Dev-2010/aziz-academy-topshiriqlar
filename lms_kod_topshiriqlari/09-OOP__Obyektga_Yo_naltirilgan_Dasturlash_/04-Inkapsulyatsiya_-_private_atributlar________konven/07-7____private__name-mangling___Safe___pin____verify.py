import sys
class Safe:
    def __init__(self, pin): self.__pin = pin
    def verify(self, try_pin): return self.__pin == try_pin

try:
    t = sys.stdin.read().split()
    pin, tp = t[0], t[1]
    if len(pin) != 4 or len(tp) != 4 or not pin.isdigit() or not tp.isdigit(): raise ValueError
    print('OK' if Safe(pin).verify(tp) else 'NO')
except (ValueError, IndexError): print('BAD')
