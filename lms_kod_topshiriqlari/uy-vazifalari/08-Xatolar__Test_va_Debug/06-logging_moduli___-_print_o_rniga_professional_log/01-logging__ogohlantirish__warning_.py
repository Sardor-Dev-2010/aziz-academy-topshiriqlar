import sys, logging
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s:%(message)s', stream=sys.stdout)
b=int(sys.stdin.read().strip())
if b<100: logging.warning('kam balans')
else: logging.info('yetarli')
