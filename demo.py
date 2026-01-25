import sys
from us_visa.logger import logging
from us_visa.exception import USvisaException

try:
    1 / 0
    print("This will not be printed.")
except Exception as e:
    logging.info(e)
    raise USvisaException(e, sys)    