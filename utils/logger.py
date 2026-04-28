from loguru import logger
import os
from datetime import datetime

# 日志文件目录
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# 日志文件名
LOG_FILE = os.path.join(LOG_DIR, f"{datetime.now().strftime('%Y-%m-%d')}.log")

# 移除默认 logger（避免重复）
logger.remove()

# 控制台日志
logger.add(
    sink=lambda msg: print(msg, end=""),
    level="INFO",
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
           "<level>{level}</level> | "
           "<cyan>{module}</cyan>:<cyan>{line}</cyan> - "
           "{message}",
)

# 文件日志
logger.add(
    LOG_FILE,
    level="INFO",
    rotation="10 MB",
    encoding="utf-8",
    enqueue=True,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {module}:{line} - {message}",
)

