import sys, logging
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s:%(message)s', stream=sys.stdout)
for s in sys.stdin.read().split():
    x=int(s)
    if x%2==0: logging.info(f'juft:{x}')
    else: logging.warning(f'toq:{x}')
