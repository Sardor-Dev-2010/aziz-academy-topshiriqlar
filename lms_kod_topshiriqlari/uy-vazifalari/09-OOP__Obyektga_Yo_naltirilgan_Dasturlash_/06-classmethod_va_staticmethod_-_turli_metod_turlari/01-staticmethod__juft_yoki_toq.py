import sys
class NumberUtils:
    @staticmethod
    def is_even(n): return n%2==0
print('Juft' if NumberUtils.is_even(int(sys.stdin.read().strip())) else 'Toq')
