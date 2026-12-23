mode = int(input())
if mode == 1:
    with open('ex11.txt', 'w') as f:
        f.write('ok')
    with open('ex11.txt') as f:
        print(f.read())
else:
    try:
        with open('mavjud_emas_fayl.txt') as f:
            f.read()
    except FileNotFoundError:
        print('NOFILE')
    except PermissionError:
        print('NOPERM')
