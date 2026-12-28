import sys
class LoggerBase:
    def log(self, msg): return 'LOG:' + msg
class FileLogger(LoggerBase):
    def log(self, msg): return 'FILE-' + super().log(msg)
try:
    msg = sys.stdin.read().strip()
    if not msg: raise ValueError
    print(FileLogger().log(msg))
except ValueError: print('BAD')
