import sys
class Serializer:
    def serialize(self, s): return s.strip()
class JsonSerializer(Serializer):
    def serialize(self, s):
        t = super().serialize(s)
        if not t: raise ValueError
        return '{"v":"' + t + '"}'

try:
    s = sys.stdin.read()
    print(JsonSerializer().serialize(s))
except ValueError: print('BAD')
