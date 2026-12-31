import sys, json
d=json.loads(sys.stdin.read().strip())
print(json.dumps({k:('otdi' if v>=60 else 'yiqildi') for k,v in d.items()}, sort_keys=True))
