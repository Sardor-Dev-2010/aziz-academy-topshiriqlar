import sys
class Config:
    theme = 'light'

try:
    mode = sys.stdin.read().strip()
    obj = Config()
    if mode == 'CLASS':
        Config.theme = 'dark'
    elif mode == 'INSTANCE':
        obj.theme = 'dark'
    else:
        raise ValueError
    print('CLASS=' + Config.theme + ' OBJ=' + obj.theme)
except (ValueError, IndexError):
    print('BAD')
