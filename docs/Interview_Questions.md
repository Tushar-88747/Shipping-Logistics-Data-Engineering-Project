# Interview Questions

## Project

Shipping & Logistics – Automotive Vehicle Shipment (RoRo)

---

# Q1. Explain your project.

Answer:

This project is an end-to-end ETL pipeline developed using Python and SQLite.

The system processes shipment forecast files received from automotive OEMs.

The pipeline validates, cleans, transforms and loads the data into SQLite for reporting and business analysis.

Vehicle CBM is calculated during transformation to support cargo capacity planning.

---

# Q2. Why did you create Vehicle_Master?

Answer:

Vehicle_Master stores static vehicle information such as dimensions and weight.

Shipment_Forecast contains only transaction data like quantity and shipment dates.

Separating master and transaction data reduces duplication and simplifies maintenance.

---

# Q3. Why calculate Vehicle_CBM?

Answer:

Vehicle_CBM represents the space occupied by a vehicle.

It is used to estimate vessel capacity requirements and support shipment planning.

---

# Q4. Why SQLite?

Answer:

SQLite provides a lightweight database that allows the ETL pipeline to be developed and tested locally.

The same ETL concepts can later be applied to enterprise databases such as Azure SQL or PostgreSQL.

---

# Q5. What validations are performed?

Answer:

- Required files exist.
- Required columns exist.
- Quantity must be greater than zero.
- ETD must be earlier than ETA.
- Shipment Status must contain valid values.

---

# Q6. What transformations are performed?

Answer:

- Remove duplicate records.
- Remove leading/trailing spaces.
- Calculate Vehicle_CBM.

---

# Q7. What is the difference between ETL and ELT?

Answer:

ETL transforms data before loading it into the database.

ELT loads raw data first and performs transformations inside the database.

This project follows the ETL approach.

---

# Q8. What would you improve if this project went into production?

Answer:

- Better logging
- Configuration management
- Automated scheduling
- Exception handling
- Unit testing
- Cloud deployment