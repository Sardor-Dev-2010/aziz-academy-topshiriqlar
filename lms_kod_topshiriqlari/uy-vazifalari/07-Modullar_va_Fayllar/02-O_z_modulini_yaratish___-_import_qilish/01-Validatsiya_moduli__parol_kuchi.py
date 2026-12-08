def uzunlik_ok(p):
    return len(p) >= 8

def raqam_bor(p):
    return any(c.isdigit() for c in p)

def kuch(p):
    if uzunlik_ok(p) and raqam_bor(p):
        return "kuchli"
    return "zaif"

p = input().strip()
print(kuch(p))