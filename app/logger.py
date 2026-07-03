from loguru import logger
import sys

# Remove default logger
logger.remove()

# Log to terminal
logger.add(
    sys.stdout,
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
)

# Log to file
logger.add(
    "logs/app.log",
    rotation="5 MB",
    retention="10 days",
    level="INFO"
)
