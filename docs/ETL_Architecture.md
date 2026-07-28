# ETL Architecture

# Project

Shipping & Logistics – Automotive Vehicle Shipment (RoRo)

---

# Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline for processing shipment forecasts received from automotive manufacturers (OEMs).

The objective is to validate, clean, transform and load shipment data into a SQLite database for reporting and analysis.

---

# ETL Workflow

```
                Source Files (CSV)
                        │
                        ▼
               read_data.py
                        │
                        ▼
          validate_files.py
                        │
                        ▼
         validate_schema.py
                        │
                        ▼
          validate_data.py
                        │
                        ▼
             clean_data.py
                        │
                        ▼
          transform_data.py
                        │
                        ▼
             load_data.py
                        │
                        ▼
                 SQLite Database
                        │
                        ▼
                 SQL Queries
                        │
                        ▼
                 Power BI Dashboard
```

---

# Extract Stage

Reads CSV files from the Raw data folder.

Input

- OEM_Master.csv
- Operator_Master.csv
- Port_Master.csv
- Vessel_Master.csv
- Vehicle_Master.csv
- Shipment_Forecast.csv

Output

Pandas DataFrames

---

# Validation Stage

Performs multiple validation checks.

File Validation

- Required files exist

Schema Validation

- Required columns exist

Business Validation

- Quantity > 0
- ETD < ETA
- Valid shipment status

---

# Cleaning Stage

The cleaning process performs:

- Remove duplicate records
- Remove leading/trailing spaces
- Standardize data formatting

---

# Transformation Stage

Business transformation includes:

Vehicle_CBM

Formula

Vehicle_CBM = Length × Width × Height

The calculated value is added to Vehicle_Master.

---

# Load Stage

Processed data is loaded into SQLite.

Tables

- OEM_Master
- Operator_Master
- Port_Master
- Vessel_Master
- Vehicle_Master
- Shipment_Forecast

---

# Reporting Layer

SQLite provides the source for:

- SQL Queries
- Business Reports
- Power BI Dashboards

---

# Technology Stack

Programming

- Python

Libraries

- pandas
- sqlite3
- pathlib
- logging

Database

- SQLite

Reporting

- SQL
- Power BI