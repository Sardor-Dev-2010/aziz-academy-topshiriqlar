class Telefon:
    def __init__(self, nom, narx):
        self.nom = nom
        self.narx = narx

pul = int(input())
n = int(input())
phones = []
for _ in range(n):
    parts = input().split()
    phones.append(Telefon(parts[0], int(parts[1])))
found = [t.nom for t in phones if t.narx <= pul]
if found:
    for nom in found:
        print(nom)
else:
    print("Yo'q")
