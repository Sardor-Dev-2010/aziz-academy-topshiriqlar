import sys
class Logger:
    def log(self, msg): return 'LOG: ' + msg
class TimeLogger(Logger):
    def log(self, msg): return '[time] ' + super().log(msg)
print(TimeLogger().log(sys.stdin.read().strip()))
