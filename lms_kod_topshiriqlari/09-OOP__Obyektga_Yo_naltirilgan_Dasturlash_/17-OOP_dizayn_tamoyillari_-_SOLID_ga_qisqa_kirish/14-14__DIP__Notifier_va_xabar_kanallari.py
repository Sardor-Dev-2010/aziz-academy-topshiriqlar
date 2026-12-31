import sys
from abc import ABC, abstractmethod
class Channel(ABC):
    @abstractmethod
    def send(self, msg): pass
class Email(Channel):
    def send(self, msg): return f'Email: {msg}'
class SMS(Channel):
    def send(self, msg): return f'SMS: {msg}'
class Notifier:
    def __init__(self, channel): self.channel = channel
    def notify(self, msg): return self.channel.send(msg)
kind, msg = sys.stdin.read().split()
ch = Email() if kind == 'email' else SMS()
print(Notifier(ch).notify(msg))
