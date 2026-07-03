import logging
import os 
os.makedirs("logs",exist_ok=True)
LOG_FILE="logs/trading.log"
def setup_logger():
    logger=logging.getLogger("TradingBot")
    #prevent duplicate handlers
    if logger.hasHandlers():
        return logger
    logger.setLevel(logging.INFO)
    formatter=logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    file_handler=logging.FileHandler(LOG_FILE)
    file_handler.setFormatter(formatter)
    console_handler=logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger