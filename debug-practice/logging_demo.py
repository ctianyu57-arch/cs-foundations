import logging

logging.basicConfig(level=logging.DEBUG)

total = 5 + 2 + 8
logging.debug(f"DEBUG: total = {total}")
logging.info("INFO: calculation finished")
logging.warning("WARNING: demo warning")
logging.error("ERROR: demo error")
print("average:", total / 3)