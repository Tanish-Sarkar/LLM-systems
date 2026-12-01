import json
import logging
import sys
from fastapi_starter.logging_config import JSONFormatter

def test_json_formattor_output():
    formatter = JSONFormatter()
    record = logging.LogRecord(
        name="test_logger",
        level=logging.INFO,
        pathname="test_logging.py",
        lineno=10,
        msg="Application started",
        args=(),
        exc_info=sys.exc_info(),
    )
    output = formatter.format(record)
    log_data = json.loads(output)

    assert log_data["level"] == "INFO"
    assert log_data["logger"] == "test_logger"
    assert log_data["message"] == "Application started"
    assert log_data["module"] == "test_logging"
    assert "timestamp" in log_data


def test_json_formatter_includes_exception():
    formatter = JSONFormatter()

    try:
        10 / 0
    except ZeroDivisionError:
        record = logging.LogRecord(
            name="test_logger",
            level=logging.ERROR,
            pathname="test_logging.py",
            lineno=30,
            msg="Division operation failed",
            args=(),
            exc_info=sys.exc_info(),
        )

    output = formatter.format(record)
    log_data = json.loads(output)

    assert log_data["level"] == "ERROR"
    assert log_data["message"] == "Division operation failed"
    assert "exception" in log_data
    assert "ZeroDivisionError" in log_data["exception"]
    assert "division by zero" in log_data["exception"]


def test_json_formatter_without_exception():
    formatter = JSONFormatter()

    record = logging.LogRecord(
        name="test_logger",
        level=logging.WARNING,
        pathname="test_logging.py",
        lineno=40,
        msg="Configuration value is missing",
        args=(),
        exc_info=None,
    )

    output = formatter.format(record)
    log_data = json.loads(output)

    assert log_data["level"] == "WARNING"
    assert log_data["message"] == "Configuration value is missing"
    assert "exception" not in log_data



def test_logger_respects_log_level():
    logger = logging.getLogger("test_level_logger")

    logger.setLevel(logging.WARNING)

    assert logger.isEnabledFor(logging.DEBUG) is False
    assert logger.isEnabledFor(logging.INFO) is False
    assert logger.isEnabledFor(logging.WARNING) is True
    assert logger.isEnabledFor(logging.ERROR) is True
