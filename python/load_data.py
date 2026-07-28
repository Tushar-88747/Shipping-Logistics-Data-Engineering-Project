import sqlite3
import pandas as pd

from config import BASE_DIR
from config import RAW_DATA_DIR
from config import MASTER_DATA_DIR
from config import CURATED_DATA_DIR
from logger import logger


def load_data():

    print("=" * 60)
    print("LOADING DATA INTO SQLITE")
    print("=" * 60)

    database_path = BASE_DIR / "database" / "shipping.db"

    connection = sqlite3.connect(database_path)

    tables = {

        "OEM_Master":
            MASTER_DATA_DIR / "OEM_Master.csv",

        "Operator_Master":
            MASTER_DATA_DIR / "Operator_Master.csv",

        "Port_Master":
            MASTER_DATA_DIR / "Port_Master.csv",

        "Vessel_Master":
            MASTER_DATA_DIR / "Vessel_Master.csv",

        "Vehicle_Master":
            CURATED_DATA_DIR / "Vehicle_Master_Transformed.csv",

        "Shipment_Forecast":
            RAW_DATA_DIR / "Shipment_Forecast.csv"
    }

    for table_name, file_path in tables.items():

        df = pd.read_csv(file_path)

        df.to_sql(
            table_name,
            connection,
            if_exists="replace",
            index=False
        )

        print(f"Loaded : {table_name}")

    connection.close()

    logger.info("Database Loading Completed")

    return True


if __name__ == "__main__":
    load_data()