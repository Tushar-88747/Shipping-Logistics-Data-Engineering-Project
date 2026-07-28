import logging

from config import LOG_DIR

LOG_FILE = LOG_DIR / "etl.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("ETL")


def initialize_logger():
    logger.info("=" * 60)
    logger.info("Logger Initialized Successfully")
    logger.info("=" * 60)


if __name__ == "__main__":
    initialize_logger()
    print("Logger Initialized Successfully")
    print(f"Log File : {LOG_FILE}")