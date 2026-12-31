import sys, logging
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s:%(message)s', stream=sys.stdout)
n=int(sys.stdin.read().strip())
if n<0: logging.error('manfiy')
else: logging.info('musbat')
