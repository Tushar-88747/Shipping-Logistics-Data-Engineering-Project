import pandas as pd

from config import RAW_DATA_DIR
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

print("=" * 60)
print("SCHEMA VALIDATION")
print("=" * 60)

all_valid = True

for file_name, expected_columns in expected_schema.items():

    df = pd.read_csv(RAW_DATA_DIR / file_name)

    actual_columns = list(df.columns)

    if actual_columns == expected_columns:
        print(f"✅ {file_name}")

    else:
        print(f"❌ {file_name}")

        print("Expected:")
        print(expected_columns)

        print("Found:")
        print(actual_columns)

        logger.error(f"Schema mismatch in {file_name}")

        all_valid = False

print("\n" + "=" * 60)

if all_valid:
    print("SCHEMA VALIDATION PASSED")
    logger.info("Schema Validation Passed")

else:
    print("SCHEMA VALIDATION FAILED")
    logger.error("Schema Validation Failed")

print("=" * 60)