import sys
class LoggerMixin:
    def log(self, msg):
        print('LOG:' + msg)

class Service(LoggerMixin):
    def run(self, action):
        self.log(action)
        print('DONE')

action = sys.stdin.read().strip()
if not action:
    print('BAD')
else:
    Service().run(action)
