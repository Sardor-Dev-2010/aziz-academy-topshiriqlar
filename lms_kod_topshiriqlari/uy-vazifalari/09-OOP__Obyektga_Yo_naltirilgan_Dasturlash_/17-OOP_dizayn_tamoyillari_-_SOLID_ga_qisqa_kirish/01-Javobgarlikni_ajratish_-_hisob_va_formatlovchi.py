import sys
class Hisob:
    def __init__(self, summa): self.summa=summa
class Formatlovchi:
    def format(self, hisob): return f"Narx: {hisob.summa} so'm"
print(Formatlovchi().format(Hisob(int(sys.stdin.read().strip()))))
