import sys
import time

from config import show_configuration
from logger import initialize_logger, logger

from read_data import read_data
from validate_schema import validate_schema
from validate_data import validate_data
from clean_data import clean_data
from transform_data import transform_data
from load_data import load_data


def run_pipeline():

    start_time = time.time()

    show_configuration()

    initialize_logger()

    print("=" * 60)
    print("STARTING ETL PIPELINE")
    print("=" * 60)

    logger.info("Pipeline Started")

    try:

        read_data()

        validate_schema()

        validate_data()

        clean_data()

        transform_data()

        load_data()

        execution_time = round(
            time.time() - start_time,
            2
        )

        print("\n" + "=" * 60)
        print("PIPELINE COMPLETED SUCCESSFULLY")
        print("=" * 60)
        print(f"Execution Time : {execution_time} seconds")
        print("=" * 60)

        logger.info("Pipeline Completed Successfully")

        return 0

    except Exception as error:

        logger.exception(error)

        print("\n" + "=" * 60)
        print("PIPELINE FAILED")
        print("=" * 60)
        print(error)
        print("=" * 60)

        return 1


if __name__ == "__main__":
    sys.exit(run_pipeline())