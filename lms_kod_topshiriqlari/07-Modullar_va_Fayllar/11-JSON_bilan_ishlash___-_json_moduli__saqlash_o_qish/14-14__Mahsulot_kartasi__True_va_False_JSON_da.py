import json
nom = input()
narx = int(input())
mavjud = input().strip().lower() == 'ha'
obj = {"nom": nom, "narx": narx, "mavjud": mavjud}
print(json.dumps(obj, ensure_ascii=False))
