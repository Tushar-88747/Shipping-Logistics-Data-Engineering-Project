import pandas as pd

from config import RAW_DATA_DIR, CLEANED_DATA_DIR
from logger import logger


def clean_data():

    print("=" * 60)
    print("DATA CLEANING")
    print("=" * 60)

    logger.info("Data Cleaning Started")

    shipment_df = pd.read_csv(
        RAW_DATA_DIR / "Shipment_Forecast.csv"
    )

    text_columns = shipment_df.select_dtypes(include="object").columns

    for column in text_columns:
        shipment_df[column] = shipment_df[column].str.strip()

    before = len(shipment_df)

    shipment_df = shipment_df.drop_duplicates()

    after = len(shipment_df)

    duplicates_removed = before - after

    output_file = CLEANED_DATA_DIR / "Shipment_Forecast_Cleaned.csv"

    shipment_df.to_csv(output_file, index=False)

    print(f"Rows Before        : {before}")
    print(f"Rows After         : {after}")
    print(f"Duplicates Removed : {duplicates_removed}")

    logger.info("Data Cleaning Completed")

    return output_file


if __name__ == "__main__":
    clean_data()