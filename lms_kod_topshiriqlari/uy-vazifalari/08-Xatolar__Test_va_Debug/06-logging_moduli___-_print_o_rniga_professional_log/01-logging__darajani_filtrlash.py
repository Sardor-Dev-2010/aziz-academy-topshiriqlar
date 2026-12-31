import sys, logging
mode=sys.stdin.read().strip()
logging.basicConfig(level=(logging.WARNING if mode=='quiet' else logging.DEBUG), format='%(levelname)s:%(message)s', stream=sys.stdout)
logging.info('boshlandi'); logging.error('xato')
