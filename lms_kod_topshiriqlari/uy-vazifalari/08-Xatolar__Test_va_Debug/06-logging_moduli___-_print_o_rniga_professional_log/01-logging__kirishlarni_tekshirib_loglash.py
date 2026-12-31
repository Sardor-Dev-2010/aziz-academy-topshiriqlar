import sys, logging
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s:%(message)s', stream=sys.stdout)
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); ok=0
for s in lines[1:1+n]:
    try:
        v=int(s.strip()); logging.info(f'ok:{v}'); ok+=1
    except ValueError: logging.error(f'notogri:{s}')
logging.info(f'jami:{ok}')
