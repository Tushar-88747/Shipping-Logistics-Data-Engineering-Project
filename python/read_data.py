import pandas as pd

from config import RAW_DATA_DIR
from logger import logger


def read_data():
    """
    Reads all CSV files from the Raw Data folder.

    Returns
    -------
    dict
        Dictionary containing DataFrames.
    """

    dataframes = {}

    csv_files = sorted(RAW_DATA_DIR.glob("*.csv"))

    print("=" * 60)
    print("STARTING DATA INGESTION")
    print("=" * 60)

    logger.info("Starting Data Ingestion")

    for file in csv_files:

        print(f"\nReading : {file.name}")

        df = pd.read_csv(file)

        dataframes[file.stem] = df

        logger.info(f"{file.name} loaded successfully.")

        print(f"Rows    : {len(df)}")
        print(f"Columns : {len(df.columns)}")

    print("\n" + "=" * 60)
    print("DATA INGESTION COMPLETED")
    print("=" * 60)

    logger.info("Data Ingestion Completed Successfully")

    return dataframes


if __name__ == "__main__":
    read_data()