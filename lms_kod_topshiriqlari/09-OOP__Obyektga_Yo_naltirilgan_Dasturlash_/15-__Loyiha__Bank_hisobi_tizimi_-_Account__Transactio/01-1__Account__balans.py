import sys
class Account:
    def __init__(self, balance): self.balance = balance
print(Account(int(sys.stdin.read().strip())).balance)
