import logging
import sys
logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stdout)
yosh = int(input())
parol = input()
if yosh < 18:
    logging.error("AGE")
elif len(parol) < 6:
    logging.error("PASS")
else:
    logging.info("OK")
