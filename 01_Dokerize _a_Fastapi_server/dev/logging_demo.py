import logging

logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s | %(levelname)s | %(message)s | %(name)s | %(filename)s | %(lineno)d"
)

logger = logging.getLogger(__name__)

logging.debug("This is a debugging message")
logging.info("Application started successfully")
logging.warning("Configuration value is missing")
logging.error("Database connection failed")
logging.critical("Application cannot continue")

try:
    result = 10 / 0
except ZeroDivisionError:
    logger.exception("Division operation failed")
