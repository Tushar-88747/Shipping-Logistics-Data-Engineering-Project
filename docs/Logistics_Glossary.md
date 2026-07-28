# Logistics & Data Engineering Glossary

## Project

Shipping & Logistics – Automotive Vehicle Shipment (RoRo)

---

## Logistics Terms

### OEM (Original Equipment Manufacturer)

A company that manufactures vehicles.

Examples:
- Toyota
- Hyundai
- Kia
- Honda
- Ford

---

### RoRo (Roll-on / Roll-off)

A type of vessel where vehicles are driven on and off using ramps instead of being lifted by cranes.

---

### CBM (Cubic Meter)

The volume occupied by a vehicle.

Formula:

CBM = Length × Width × Height

Used for cargo capacity planning.

---

### ETD (Estimated Time of Departure)

The planned departure time of a shipment.

---

### ETA (Estimated Time of Arrival)

The planned arrival time of a shipment.

---

### Voyage

A single journey made by a vessel from one port to another.

A vessel performs many voyages during its lifetime.

---

### Vessel

A ship used to transport cargo.

In this project, vessels transport vehicles.

---

### Operator

The company responsible for operating one or more vessels.

---

### Port

A location where vessels load or unload cargo.

---

### Capacity Planning

Estimating whether enough vessel space exists for all planned shipments.

---

### Stowage Planning

Planning how vehicles are arranged inside a vessel to maximize space and maintain safety.

---

### VIN (Vehicle Identification Number)

A unique identifier assigned to an individual vehicle.

This project focuses on shipment forecasts, so VIN is outside the current scope.

---

## Data Engineering Terms

### ETL

Extract → Transform → Load

The process of preparing data for reporting and analytics.

---

### Source System

The system that provides the original data.

In this project, source data arrives as CSV files.

---

### Target System

The destination where processed data is stored.

In this project, SQLite is the target system.

---

### Data Validation

Checking whether incoming data meets expected rules and quality standards.

---

### Data Cleaning

Correcting or removing invalid, duplicate, or inconsistent data.

---

### Data Transformation

Converting cleaned data into a business-ready format.

Example:
Calculating Vehicle_CBM.

---

### Data Dictionary

Documentation describing every table and every column.

---

### Primary Key (PK)

A column that uniquely identifies each row in a table.

Example:
Vehicle_ID

---

### Foreign Key (FK)

A column that references the Primary Key of another table.

Example:
OEM_ID in Vehicle_Master.

---

### SQL (Structured Query Language)

The language used to retrieve and analyze data stored in databases.

---

### KPI (Key Performance Indicator)

A measurable business metric.

Examples:
- Total Shipments
- Total CBM
- Average CBM

---

### DWH (Data Warehouse)

A centralized repository used for reporting and analytics.

Examples:
- Snowflake
- Amazon Redshift
- Azure Synapse Analytics

---

### OLTP (Online Transaction Processing)

Operational systems that handle day-to-day business transactions.

Examples:
Banking systems, retail billing, order processing.