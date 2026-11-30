import logging
import json
from datetime import datetime, timezone

class JSONFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        log_data = {
            "timestamp": datetime.fromtimestamp(
                record.created,
                tz=timezone.utc
            ).isoformat(),

            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module
        }
        return json.dumps(log_data)

"""
def setup_logger():
    # Step 1: Create a named logger
    logger = logging.getLogger("fastapi_server")
    # Step 2: Create a StreamHandler
    handler = logging.StreamHandler()
    # Step 3: Create JSONFormatter
    formatter = JSONFormatter()
    # Step 4: Attach formatter to handler
    handler.setFormatter(formatter)
    # Step 5: Attach handler to logger
    logger.addHandler(handler)
    # Step 6: Set logger level
    logger.setLevel(logging.INFO)
    # Step 7: Return logger
    return logger
"""

def setup_logger():
    # Step 1: Get the existing logger or create it
    logger = logging.getLogger("fastapi_server")
    # Step 2: Check whether the logger already has handlers
    if not logger.handlers:
        # Step 3: Create a console handler
        handler = logging.StreamHandler()
        # Step 4: Create our custom JSON formatter
        formatter = JSONFormatter()
        # Step 5: Attach the formatter to the handler
        handler.setFormatter(formatter)
        # Step 6: Attach the handler to the logger
        logger.addHandler(handler)
    # Step 7: Configure the logging level
    logger.setLevel(logging.INFO)
    # Step 8: Return the configured logger
    return logger


# if __name__ == "__main__":

#     formatter = JSONFormatter()

#     record = logging.LogRecord(
#         name="fastapi_starter.server",
#         level=logging.INFO,
#         pathname=__file__,
#         lineno=10,
#         msg="Application started",
#         args=(),
#         exc_info=None
#     )

#     print(formatter.format(record))
#     # Test 2: Test the complete logging pipeline
#     logger = setup_logger()

#     logger.info("Application started")
#     logger.warning("Configuration issue detected")
#     logger.error("Something went wrong")

# if __name__ == "__main__":

#     logger = setup_logger()
#     logger = setup_logger()

#     logger.info("Testing duplicate handlers")


if __name__ == "__main__":

    logger1 = setup_logger()
    logger2 = setup_logger()

    print("Same logger:", logger1 is logger2)
    print("Number of handlers:", len(logger1.handlers))

    logger1.info("Testing duplicate handlers")
