# Banking Risk Analytics Dashboard

## Project Overview

The Banking Risk Analytics Dashboard is a data analytics project developed to analyze banking transactions and identify fraudulent activities using interactive visualizations and risk analysis techniques.

This project uses an ETL pipeline built with Python to process raw transaction data, stores the cleaned data in PostgreSQL, and visualizes insights through an interactive Power BI dashboard.

The dashboard helps in:
- Monitoring fraudulent transactions
- Understanding transaction patterns
- Analyzing fraud trends
- Tracking transaction distribution
- Evaluating fraud risk levels

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python | ETL Pipeline |
| Pandas | Data Cleaning & Transformation |
| PostgreSQL | Database Storage |
| SQL | KPI Queries & Data Analysis |
| Power BI | Interactive Dashboard |
| SQLAlchemy | Database Connection |

---

# Project Architecture

```text
Raw CSV Data
      ↓
Python ETL Pipeline
      ↓
Processed & Cleaned Data
      ↓
PostgreSQL Database
      ↓
Power BI Dashboard
      ↓
Business Insights & Fraud Analysis
```

---

# Folder Structure

```text
Banking-Risk-Analytics/
│
├── data/
│   ├── raw/
│   │   └── fraud.csv
│   └── processed/
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
│
├── sql/
│   ├── schema.sql
│   └── kpi_queries.sql
│
├── notebooks/
│
├── powerbi/
│   └── Fraud_Detection_Dashboard.pbix
│
├── visuals/
│   └── dashboard.png
│
├── requirements.txt
└── README.md
```

---

# ETL Workflow

## Extract
- Read raw banking transaction data from CSV files.

## Transform
- Removed null values
- Removed duplicate records
- Performed fraud-related transformations
- Prepared data for analysis

## Load
- Loaded cleaned data into PostgreSQL database for reporting and analytics.

---

# SQL Analysis

SQL queries were used to:
- Calculate fraud rate
- Count total transactions
- Analyze transaction types
- Generate KPI metrics
- Identify suspicious transaction patterns

---

# Power BI Dashboard Features

The dashboard includes:

- Total Transactions KPI
- Fraud Cases KPI
- Fraud Rate Analysis
- Transaction Volume Distribution
- Fraud vs Non-Fraud Comparison
- Fraud Activity Trend
- Fraud Risk Level Indicator
- Interactive Slicers
- Transaction Type Analysis

---

# Dashboard Preview

Add your dashboard screenshot inside:

```text
visuals/dashboard.png
```

---

# Key Business Insights

- CASH_OUT transactions showed the highest transaction volume.
- Fraudulent transactions represented a very small percentage of total transactions.
- Fraud trends fluctuated across transaction steps.
- Transaction distribution was heavily concentrated in CASH_OUT and PAYMENT categories.

# Future Improvements

- Add Machine Learning fraud prediction model
- Deploy dashboard using Streamlit
- Add real-time fraud monitoring
- Implement alert system for suspicious transactions
