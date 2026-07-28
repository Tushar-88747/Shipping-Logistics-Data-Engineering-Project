import pandas as pd

from config import RAW_DATA_DIR
from logger import logger


def validate_data():

    print("=" * 60)
    print("DATA VALIDATION")
    print("=" * 60)

    logger.info("Data Validation Started")

    shipment_df = pd.read_csv(
        RAW_DATA_DIR / "Shipment_Forecast.csv"
    )

    shipment_df["ETD"] = pd.to_datetime(shipment_df["ETD"])
    shipment_df["ETA"] = pd.to_datetime(shipment_df["ETA"])

    validation_passed = True

    invalid_qty = shipment_df[
        shipment_df["Quantity"] <= 0
    ]

    if invalid_qty.empty:
        print("✅ Quantity Validation Passed")
    else:
        print("❌ Quantity Validation Failed")
        validation_passed = False

    invalid_dates = shipment_df[
        shipment_df["ETD"] >= shipment_df["ETA"]
    ]

    if invalid_dates.empty:
        print("✅ Date Validation Passed")
    else:
        print("❌ Date Validation Failed")
        validation_passed = False

    allowed_status = [
        "Planned",
        "Confirmed",
        "Delayed",
        "Cancelled"
    ]

    invalid_status = shipment_df[
        ~shipment_df["Status"].isin(allowed_status)
    ]

    if invalid_status.empty:
        print("✅ Status Validation Passed")
    else:
        print("❌ Status Validation Failed")
        validation_passed = False

    print("\n" + "=" * 60)

    if validation_passed:
        print("DATA VALIDATION PASSED")
        logger.info("Data Validation Passed")
    else:
        print("DATA VALIDATION FAILED")
        logger.error("Data Validation Failed")
        raise ValueError("Data Validation Failed")

    print("=" * 60)

    return True


if __name__ == "__main__":
    validate_data()