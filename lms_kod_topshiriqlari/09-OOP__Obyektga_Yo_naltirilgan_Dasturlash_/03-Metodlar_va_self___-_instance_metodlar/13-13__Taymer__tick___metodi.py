import sys
class Timer:
    def __init__(self, seconds):
        self.seconds = seconds
    def tick(self):
        if self.seconds > 0:
            self.seconds -= 1
        return self.seconds

try:
    t = sys.stdin.read().split()
    seconds, k = int(t[0]), int(t[1])
    if seconds < 0 or k < 0: raise ValueError
    timer = Timer(seconds)
    for _ in range(k): timer.tick()
    print(timer.seconds)
except (ValueError, IndexError):
    print('BAD')
