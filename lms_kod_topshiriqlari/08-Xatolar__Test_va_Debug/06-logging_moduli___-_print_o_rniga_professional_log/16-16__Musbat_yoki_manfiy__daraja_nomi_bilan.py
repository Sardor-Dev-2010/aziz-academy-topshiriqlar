import logging
import sys
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s", stream=sys.stdout)
n = int(input())
if n >= 0:
    logging.info("musbat")
else:
    logging.error("manfiy")
