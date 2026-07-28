# Business Requirements

# Project

Shipping & Logistics – Automotive Vehicle Shipment (RoRo)

---

# Objective

Build an ETL pipeline that processes shipment forecasts received from automotive manufacturers (OEMs) and prepares clean, validated, and transformed data for reporting and capacity planning.

---

# Business Process

1. OEMs submit shipment forecasts.
2. The ETL pipeline validates the files and their structure.
3. Invalid data is rejected or reported.
4. Clean data is transformed.
5. Vehicle CBM (Cubic Meter) is calculated.
6. Data is loaded into the reporting database.
7. SQL queries support business reporting and analysis.

---

# Functional Requirements

## FR-1

The system shall validate that all required source files are present.

---

## FR-2

The system shall validate the schema of each input file.

---

## FR-3

The system shall validate business rules, including:

- Quantity > 0
- ETD < ETA
- Valid shipment status

---

## FR-4

The system shall remove duplicate records.

---

## FR-5

The system shall remove leading and trailing spaces from text fields.

---

## FR-6

The system shall calculate Vehicle_CBM.

Vehicle_CBM = Length × Width × Height

---

## FR-7

The system shall load processed data into SQLite.

---

## FR-8

The database shall support SQL reporting and business analysis.

---

# Business Rules

- Each Vehicle belongs to one OEM.
- Each Vessel belongs to one Operator.
- Shipment Forecast must reference valid master data.
- Vehicle_CBM is derived during transformation.
- Raw source files are never modified.

---

# Expected Business Benefits

- Improved data quality
- Consistent shipment forecasts
- Faster reporting
- Better vessel capacity planning
- Reliable analytics