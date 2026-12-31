import sys
class Bird:
    def move(self): return 'yuribdi'
class Sparrow(Bird):
    def move(self): return 'uchyapti'
def describe(bird): return bird.move()
b = Sparrow() if sys.stdin.read().strip() == 'sparrow' else Bird()
print(describe(b))
