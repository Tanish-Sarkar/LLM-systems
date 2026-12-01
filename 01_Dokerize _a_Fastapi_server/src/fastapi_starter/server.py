from fastapi import FastAPI, status
from pydantic import BaseModel, Field
from fastapi_starter.config import settings
from fastapi_starter.logging_config import setup_logger
import logging

class QueryRequest(BaseModel):
    query: str = Field(
        min_length=1,
        max_length=300,
    )

logger = setup_logger()

app = FastAPI(
    title = settings.APP_NAME,
    debug = settings.DEBUG
)

@app.get("/")
async def root():
    logger.warning("TEST: Application warning log")
    logger.info("TEST: Application info log")
    return {"message" : "welcome to the world server"}

@app.get("/health")
async def health():
    return {"message" : "Good Condition", "status" : status.HTTP_200_OK}


@app.post("/query")
async def query(item : QueryRequest):
    return {
        "query" : item.query,
        "message" : "query recieved"
    }


@app.get("/config-check")
async def config_check():
    return {
        "app_name": settings.APP_NAME,
        "environment": settings.APP_ENV,
        "debug": settings.DEBUG,
        "log_level": settings.LOG_LEVEL
    }


# @app.get("/debug-logging")
# async def debug_logging():
#     logger_names = [
#         "",
#         "fastapi_server",
#         "uvicorn",
#         "uvicorn.error",
#         "uvicorn.access",
#     ]

#     result = {}

#     for name in logger_names:
#         current_logger = logging.getLogger(name)

#         result[name or "root"] = {
#             "level": logging.getLevelName(current_logger.level),
#             "effective_level": logging.getLevelName(
#                 current_logger.getEffectiveLevel()
#             ),
#             "propagate": current_logger.propagate,
#             "handlers": [
#                 type(handler).__name__
#                 for handler in current_logger.handlers
#             ],
#         }

#     return result
