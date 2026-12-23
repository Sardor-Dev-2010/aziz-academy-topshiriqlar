import json
s = input()
if s.strip() == '':
    print('TYPE')
else:
    try:
        json.loads(s)
    except json.JSONDecodeError:
        print('INVALID')
    else:
        print('OK')
