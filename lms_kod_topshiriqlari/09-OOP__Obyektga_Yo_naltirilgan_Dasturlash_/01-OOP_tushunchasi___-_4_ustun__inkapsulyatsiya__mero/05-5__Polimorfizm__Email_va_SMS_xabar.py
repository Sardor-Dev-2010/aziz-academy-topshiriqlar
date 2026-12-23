class EmailNotifier:
    def send(self, to, msg):
        return f'EMAIL->{to}: {msg}'

class SmsNotifier:
    def send(self, to, msg):
        return f'SMS->{to}: {msg}'

kind = input().strip()
to = input().strip()
msg = input().strip()
if kind == 'EMAIL':
    n = EmailNotifier()
elif kind == 'SMS':
    n = SmsNotifier()
else:
    n = None
if n is None or not to or not msg:
    print('BAD')
else:
    print(n.send(to, msg))
