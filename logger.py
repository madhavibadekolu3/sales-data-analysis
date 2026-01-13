import logging
import os

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)  # create logs folder if not exists

LOG_FILE = os.path.join(LOG_DIR, "sales_qnty.log")

# Basic logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),  # logs to file
        logging.StreamHandler()         # logs to console
    ]
)

# Create logger object
logger = logging.getLogger(__name__)
