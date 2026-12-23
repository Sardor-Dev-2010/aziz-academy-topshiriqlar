class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    def get_c(self):
        return int(round(self._celsius))
    def get_f(self):
        return int(round(self._celsius * 9 / 5 + 32))

scale = input().strip()
try:
    t = int(input())
except ValueError:
    t = None
if t is None or scale not in ('C', 'F'):
    print('BAD')
else:
    if scale == 'C':
        temp = Temperature(t)
    else:
        temp = Temperature((t - 32) * 5 / 9)
    print('C=' + str(temp.get_c()))
    print('F=' + str(temp.get_f()))
