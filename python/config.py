from pathlib import Path

# ==========================================
# PROJECT ROOT DIRECTORY
# ==========================================
BASE_DIR = Path(__file__).resolve().parent.parent

# ==========================================
# DATA DIRECTORIES
# ==========================================
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
MASTER_DATA_DIR = BASE_DIR / "data" / "master_data"
CLEANED_DATA_DIR = BASE_DIR / "data" / "cleaned"
CURATED_DATA_DIR = BASE_DIR / "data" / "curated"

# ==========================================
# LOG DIRECTORY
# ==========================================
LOG_DIR = BASE_DIR / "logs"

# ==========================================
# CREATE REQUIRED FOLDERS
# ==========================================
for folder in [
    CLEANED_DATA_DIR,
    CURATED_DATA_DIR,
    LOG_DIR
]:
    folder.mkdir(parents=True, exist_ok=True)


def show_configuration():
    print("=" * 60)
    print("PROJECT CONFIGURATION")
    print("=" * 60)
    print(f"Master Data Folder : {MASTER_DATA_DIR}")
    print(f"Project Directory : {BASE_DIR}")
    print(f"Raw Data Folder   : {RAW_DATA_DIR}")
    print(f"Cleaned Folder    : {CLEANED_DATA_DIR}")
    print(f"Curated Folder    : {CURATED_DATA_DIR}")
    print(f"Log Folder        : {LOG_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    show_configuration()