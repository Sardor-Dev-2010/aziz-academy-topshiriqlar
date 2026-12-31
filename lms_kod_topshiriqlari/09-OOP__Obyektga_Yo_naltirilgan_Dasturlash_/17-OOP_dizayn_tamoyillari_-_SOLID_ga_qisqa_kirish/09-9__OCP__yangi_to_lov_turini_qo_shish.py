import sys
class Payment:
    def pay(self, amount): return f"To'landi: {amount}"
class CardPayment(Payment):
    def pay(self, amount): return f'Karta orqali: {amount}'
kind, amount = sys.stdin.read().split()
p = CardPayment() if kind == 'card' else Payment()
print(p.pay(int(amount)))
