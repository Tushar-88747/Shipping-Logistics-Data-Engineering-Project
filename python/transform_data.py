import pandas as pd

from config import MASTER_DATA_DIR
from config import CURATED_DATA_DIR
from logger import logger


def transform_data():

    print("=" * 60)
    print("DATA TRANSFORMATION")
    print("=" * 60)

    logger.info("Transformation Started")

    vehicle_df = pd.read_csv(
        MASTER_DATA_DIR / "Vehicle_Master.csv"
    )

    vehicle_df["Vehicle_CBM"] = (
        vehicle_df["Length_m"]
        * vehicle_df["Width_m"]
        * vehicle_df["Height_m"]
    ).round(3)

    output_file = CURATED_DATA_DIR / "Vehicle_Master_Transformed.csv"

    vehicle_df.to_csv(output_file, index=False)

    print("Vehicle_CBM Created Successfully")
    print(f"Records : {len(vehicle_df)}")

    logger.info("Transformation Completed")

    return output_file


if __name__ == "__main__":
    transform_data()