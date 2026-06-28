from loguru import logger

logger.add(
    "logs/groq.log",
    rotation="10 MB"
)