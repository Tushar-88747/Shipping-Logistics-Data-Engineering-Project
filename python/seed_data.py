import pandas as pd

from config import RAW_DATA_DIR
from logger import logger


def save_csv(data, columns, filename):
    """Create DataFrame and save as CSV"""
    df = pd.DataFrame(data, columns=columns)
    output_path = RAW_DATA_DIR / filename
    df.to_csv(output_path, index=False)

    logger.info(f"{filename} created successfully.")
    print(f"✅ {filename} created")


# ---------------------------------
# OEM MASTER
# ---------------------------------

oem_data = [
    ["OEM001", "Toyota", "Japan"],
    ["OEM002", "Hyundai", "South Korea"],
    ["OEM003", "Honda", "Japan"],
    ["OEM004", "Mahindra", "India"],
    ["OEM005", "Tata Motors", "India"],
    ["OEM006", "Suzuki", "Japan"],
    ["OEM007", "Kia", "South Korea"],
    ["OEM008", "Nissan", "Japan"],
    ["OEM009", "Ford", "USA"],
    ["OEM010", "Volkswagen", "Germany"]
]

save_csv(
    oem_data,
    ["OEM_ID", "OEM_Name", "Country"],
    "OEM_Master.csv"
)

# ---------------------------------
# OPERATOR MASTER
# ---------------------------------

operator_data = [
    ["OP001", "Wallenius Wilhelmsen", "Norway"],
    ["OP002", "NYK Line", "Japan"],
    ["OP003", "MOL", "Japan"],
    ["OP004", "K Line", "Japan"],
    ["OP005", "Grimaldi", "Italy"]
]

save_csv(
    operator_data,
    ["Operator_ID", "Operator_Name", "Country"],
    "Operator_Master.csv"
)

# ---------------------------------
# PORT MASTER
# ---------------------------------

port_data = [
    ["P001", "INMAA", "Chennai", "India"],
    ["P002", "INNSA", "Nhava Sheva", "India"],
    ["P003", "SGSIN", "Singapore", "Singapore"],
    ["P004", "JPYOK", "Yokohama", "Japan"],
    ["P005", "DEHAM", "Hamburg", "Germany"],
    ["P006", "USLAX", "Los Angeles", "USA"],
    ["P007", "AUMEL", "Melbourne", "Australia"],
    ["P008", "BRSSZ", "Santos", "Brazil"]
]

save_csv(
    port_data,
    ["Port_ID", "Port_Code", "Port_Name", "Country"],
    "Port_Master.csv"
)

# ---------------------------------
# VESSEL MASTER
# ---------------------------------

vessel_data = [
    ["VS001", "MV Ocean Star", "OP001", 6500, 12],
    ["VS002", "MV Ocean Queen", "OP002", 7200, 13],
    ["VS003", "MV Neptune", "OP003", 6100, 11],
    ["VS004", "MV Horizon", "OP004", 6800, 12],
    ["VS005", "MV Atlantic", "OP005", 7000, 13]
]

save_csv(
    vessel_data,
    ["Vessel_ID", "Vessel_Name", "Operator_ID", "Capacity", "Deck_Count"],
    "Vessel_Master.csv"
)

print("\n🎉 Master Data Generation Completed Successfully!")