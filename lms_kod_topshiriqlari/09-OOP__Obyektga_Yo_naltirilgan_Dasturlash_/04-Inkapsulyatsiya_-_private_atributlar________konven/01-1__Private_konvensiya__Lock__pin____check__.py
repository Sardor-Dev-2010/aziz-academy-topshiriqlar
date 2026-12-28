import sys
class Lock:
    def __init__(self, pin): self._pin = pin
    def check(self, try_pin): return self._pin == try_pin

try:
    t = sys.stdin.read().split()
    pin, tp = t[0], t[1]
    if len(pin) != 4 or len(tp) != 4 or not pin.isdigit() or not tp.isdigit(): raise ValueError
    print('OK' if Lock(pin).check(tp) else 'NO')
except (ValueError, IndexError): print('BAD')
