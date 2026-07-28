import pandas as pd

from config import RAW_DATA_DIR
from config import MASTER_DATA_DIR
from logger import logger


expected_schema = {

    "OEM_Master.csv": [
        "OEM_ID",
        "OEM_Name",
        "Country"
    ],

    "Operator_Master.csv": [
        "Operator_ID",
        "Operator_Name",
        "Country"
    ],

    "Port_Master.csv": [
        "Port_ID",
        "Port_Code",
        "Port_Name",
        "Country"
    ],

    "Vessel_Master.csv": [
        "Vessel_ID",
        "Vessel_Name",
        "Operator_ID",
        "Capacity",
        "Deck_Count"
    ],

    "Vehicle_Master.csv": [
        "Vehicle_ID",
        "OEM_ID",
        "Vehicle_Name",
        "Vehicle_Type",
        "Length_m",
        "Width_m",
        "Height_m",
        "Weight_kg"
    ],

    "Shipment_Forecast.csv": [
        "Shipment_ID",
        "OEM_ID",
        "Vehicle_ID",
        "Quantity",
        "Origin_Port",
        "Destination_Port",
        "Vessel_ID",
        "ETD",
        "ETA",
        "Status"
    ]
}


def validate_schema():

    print("=" * 60)
    print("SCHEMA VALIDATION")
    print("=" * 60)

    logger.info("Schema Validation Started")

    all_valid = True

    for file_name, expected_columns in expected_schema.items():

        if file_name == "Shipment_Forecast.csv":
            file_path = RAW_DATA_DIR / file_name
        else:
            file_path = MASTER_DATA_DIR / file_name

        df = pd.read_csv(file_path)

        actual_columns = list(df.columns)

        if actual_columns == expected_columns:
            print(f"✅ {file_name}")

        else:
            print(f"❌ {file_name}")
            logger.error(f"Schema mismatch : {file_name}")
            all_valid = False

    print("\n" + "=" * 60)

    if all_valid:
        print("SCHEMA VALIDATION PASSED")
        logger.info("Schema Validation Passed")
    else:
        print("SCHEMA VALIDATION FAILED")
        logger.error("Schema Validation Failed")
        raise ValueError("Schema Validation Failed")

    print("=" * 60)

    return True


if __name__ == "__main__":
    validate_schema()