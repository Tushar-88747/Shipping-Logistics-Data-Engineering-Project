# Shipping & Logistics Data Engineering Project

## Project Overview

This project is an end-to-end Data Engineering solution built for the Shipping & Logistics domain. It simulates how an automotive shipping company processes vehicle shipment forecasts received from OEMs (Original Equipment Manufacturers).

The ETL pipeline validates, cleans, transforms, and loads shipment data into a SQLite database for reporting and analysis.

---

# Business Problem

Automotive manufacturers send shipment forecast files containing vehicle quantities that need to be transported between ports.

Before these forecasts can be used for business planning, the data must be:

- Validated
- Cleaned
- Standardized
- Transformed
- Loaded into a database

This project automates that process.

---

# Technology Stack

## Programming

- Python

## Libraries

- pandas
- sqlite3
- pathlib
- logging

## Database

- SQLite

## Reporting

- SQL
- Power BI (Planned)

---

# Project Structure

```
Shipping-Logistics-Data-Engineering-Project/

├── data/
│   ├── raw/
│   ├── cleaned/
│   └── curated/
│
├── database/
│   ├── shipping.db
│   └── scripts/
│
├── docs/
│
├── logs/
│
├── python/
│
├── README.md
```

---

# ETL Workflow

```
CSV Files
    │
    ▼
Read Data
    │
    ▼
File Validation
    │
    ▼
Schema Validation
    │
    ▼
Business Validation
    │
    ▼
Data Cleaning
    │
    ▼
Data Transformation
    │
    ▼
SQLite Database
    │
    ▼
SQL Reporting
    │
    ▼
Power BI Dashboard
```

---

# Features

- File validation
- Schema validation
- Business rule validation
- Data cleaning
- Duplicate removal
- Vehicle CBM calculation
- SQLite database loading
- SQL reporting

---

# Database Tables

- OEM_Master
- Operator_Master
- Port_Master
- Vessel_Master
- Vehicle_Master
- Shipment_Forecast

---

# Business Rules

- Quantity must be greater than zero.
- ETD must be earlier than ETA.
- Shipment status must contain valid values.
- Vehicle dimensions are maintained in Vehicle_Master.
- Vehicle CBM is calculated during transformation.

---

# Documentation

Project documentation is available in the `docs` folder.

Included documents:

- Business Requirements
- Data Dictionary
- ETL Architecture
- Logistics Glossary
- Interview Questions

---

# Future Improvements

- Automated pipeline execution using `main.py`
- Enhanced logging
- Power BI dashboards
- Cloud deployment using Azure

---

# Author

Tushar Bute