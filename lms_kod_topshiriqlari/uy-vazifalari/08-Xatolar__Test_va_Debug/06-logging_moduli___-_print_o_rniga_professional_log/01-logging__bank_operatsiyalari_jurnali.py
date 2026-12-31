import sys, logging
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s:%(message)s', stream=sys.stdout)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
bal=int(lines[0]); n=int(lines[1])
for i in range(n):
    op, val = lines[2+i].split(); val=int(val)
    if op=='in': bal+=val; logging.info(f'kirim:{val}')
    else:
        if val>bal: logging.warning(f'yetarli emas:{val}')
        else: bal-=val; logging.info(f'chiqim:{val}')
logging.info(f'balans:{bal}')
