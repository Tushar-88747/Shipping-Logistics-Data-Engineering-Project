Vehicle_Master
Type: Master Data
Update Frequency: Rare (only when vehicle specifications change)

Shipment_Forecast
Type: Transaction Data
Update Frequency: Daily or whenever OEM submits a new forecast

# Data Dictionary

## Project

Shipping & Logistics – Automotive Vehicle Shipment (RoRo)

---

# 1. OEM_Master

### Purpose

Stores information about automobile manufacturers (OEMs).

### Primary Key

OEM_ID

### Columns

| Column | Description |
|---------|-------------|
| OEM_ID | Unique manufacturer ID |
| OEM_Name | Manufacturer Name |
| Country | Country of Origin |

---

# 2. Operator_Master

### Purpose

Stores vessel operator information.

### Primary Key

Operator_ID

### Columns

| Column | Description |
|---------|-------------|
| Operator_ID | Unique Operator ID |
| Operator_Name | Operator Name |
| Country | Operator Country |

---

# 3. Port_Master

### Purpose

Stores shipping port information.

### Primary Key

Port_ID

### Columns

| Column | Description |
|---------|-------------|
| Port_ID | Unique Port ID |
| Port_Code | Standard Port Code |
| Port_Name | Port Name |
| Country | Country |

---

# 4. Vessel_Master

### Purpose

Stores vessel information.

### Primary Key

Vessel_ID

### Foreign Key

Operator_ID → Operator_Master

### Columns

| Column | Description |
|---------|-------------|
| Vessel_ID | Unique Vessel ID |
| Vessel_Name | Vessel Name |
| Operator_ID | Vessel Operator |
| Capacity | Vehicle Capacity |

---

# 5. Vehicle_Master

### Purpose

Stores vehicle specifications.

### Primary Key

Vehicle_ID

### Foreign Key

OEM_ID → OEM_Master

### Columns

| Column | Description |
|---------|-------------|
| Vehicle_ID | Vehicle Identifier |
| OEM_ID | Vehicle Manufacturer |
| Vehicle_Name | Model Name |
| Vehicle_Type | Sedan, SUV, Hatchback etc. |
| Length_m | Vehicle Length |
| Width_m | Vehicle Width |
| Height_m | Vehicle Height |
| Weight_kg | Vehicle Weight |
| Vehicle_CBM | Calculated Volume |

---

# 6. Shipment_Forecast

### Purpose

Stores shipment forecast received from OEMs.

### Primary Key

Shipment_ID

### Foreign Keys

OEM_ID → OEM_Master

Vehicle_ID → Vehicle_Master

### Columns

| Column | Description |
|---------|-------------|
| Shipment_ID | Forecast ID |
| OEM_ID | Manufacturer |
| Vehicle_ID | Vehicle Model |
| Quantity | Number of Vehicles |
| ETD | Estimated Time of Departure |
| ETA | Estimated Time of Arrival |
| Status | Shipment Status |