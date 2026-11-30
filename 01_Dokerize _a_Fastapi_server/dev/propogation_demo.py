import logging

# Configure root logger
root_logger = logging.getLogger()
root_logger.setLevel(logging.INFO)

root_handler = logging.StreamHandler()
root_handler.setFormatter(
    logging.Formatter("ROOT: %(message)s")
)

root_logger.addHandler(root_handler)


# Configure child logger
logger = logging.getLogger("fastapi_server")
logger.propagate = True
logger.setLevel(logging.INFO)

child_handler = logging.StreamHandler()
child_handler.setFormatter(
    logging.Formatter("CHILD: %(message)s")
)

logger.addHandler(child_handler)


# Emit one log record
logger.info("Application started")
