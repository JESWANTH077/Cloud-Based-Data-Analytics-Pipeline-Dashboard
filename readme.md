# Cloud-Based Data Analytics Pipeline & Dashboard

An end-to-end, event-driven cloud data engineering and analytics pipeline built on AWS. This project automates the ingestion, transformation, and storage of **540,000+ retail transaction records** using Amazon S3, AWS Lambda, and Amazon RDS (PostgreSQL), paired with an interactive Streamlit and Plotly analytics dashboard hosted on Amazon EC2.

---

## Architecture Overview

```text
[Raw Retail CSV] ──▶ [Amazon S3 (Raw Bucket)]
                            │
                            ▼ (S3 ObjectCreated Event Trigger)
                    [AWS Lambda (Python / Pandas)]
                     ├── Data Cleaning & Schema Validation
                     ├── Deduplication & Type Casting
                     └── CloudWatch Logging & Error Monitoring
                            │
                            ▼ (Psycopg2 / SQLAlchemy over VPC)
                    [Amazon RDS (PostgreSQL)]
                            │
                            ▼ (SQL Analytical Queries)
                    [Amazon EC2 (Streamlit + Plotly UI)]
```

---

## Key Features

* **Event-Driven ETL Automation:** Configured S3 event notifications to automatically invoke an AWS Lambda function whenever new retail datasets are uploaded, eliminating manual batch triggers.
* **High-Volume Data Processing:** Cleaned, transformed, and loaded 540K+ retail records using Python and Pandas, handling missing values, date parsing, and revenue calculations before batch-inserting into PostgreSQL.
* **Production Debugging & Observability:** Diagnosed and resolved a native library runtime segmentation fault inside the Lambda execution environment by analyzing Amazon CloudWatch Logs and aligning compiled Pandas/NumPy layer dependencies with the target Python runtime.
* **Interactive Analytics Dashboard:** Deployed a live Streamlit web application on an EC2 instance featuring interactive Plotly visualizations for monthly revenue trends, top-performing products, regional sales breakdowns, and customer purchasing behavior.
* **Cloud Security & Access Control:** Enforced least-privilege access using custom IAM execution roles for Lambda-to-S3/RDS communication and configured VPC Security Groups to isolate database traffic strictly between Lambda, EC2, and RDS.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Cloud Infrastructure** | AWS S3, AWS Lambda, Amazon RDS, Amazon EC2, IAM, CloudWatch |
| **Data Processing & ETL** | Python, Pandas, NumPy, Psycopg2 / SQLAlchemy |
| **Database** | PostgreSQL |
| **Visualization & Frontend** | Streamlit, Plotly |

---

## Repository Structure

```text
├── lambda/
│   ├── lambda_function.py       # S3-triggered ETL script (extract, clean, load to RDS)
│   └── requirements.txt         # Lambda layer dependencies
├── dashboard/
│   ├── app.py                   # Streamlit & Plotly interactive analytics dashboard
│   ├── db.py                    # PostgreSQL connection pooling and analytical queries
│   └── requirements.txt         # EC2 dashboard dependencies
├── sql/
│   └── schema.sql               # PostgreSQL table definitions and indexes
├── .env.example                 # Template for database and AWS credentials
└── README.md
```

---

## Setup & Deployment Guide

### 1. Database Setup (Amazon RDS)
1. Provision a **PostgreSQL** instance on Amazon RDS inside your VPC.
2. Connect to the database and execute `sql/schema.sql` to create the retail transactions table and indexes:
   ```bash
   psql -h <RDS_ENDPOINT> -U <DB_USER> -d <DB_NAME> -f sql/schema.sql
   ```

### 2. Automated ETL Pipeline (Amazon S3 & AWS Lambda)
1. Create an S3 bucket (e.g., `retail-raw-data-bucket`) for incoming CSV files.
2. Package `lambda/lambda_function.py` along with Linux-compatible `pandas` and `psycopg2-binary` wheels into a Lambda deployment package or Layer.
3. Attach an **IAM Role** to the Lambda function with `AmazonS3ReadOnlyAccess`, `AWSLambdaBasicExecutionRole`, and VPC network permissions.
4. Set environment variables (`DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_PORT`) in the Lambda configuration.
5. Add an **S3 Trigger** (`s3:ObjectCreated:*` with `.csv` suffix) to invoke the function automatically upon upload.

### 3. Interactive Dashboard (Amazon EC2)
1. Launch an Ubuntu/Amazon Linux EC2 instance and configure its Security Group to allow inbound HTTP/TCP traffic on port `8501` and outbound traffic to the RDS Security Group on port `5432`.
2. Clone the repository and install dependencies:
   ```bash
   git clone https://github.com/velugurijeswanth/cloud-retail-analytics-pipeline.git
   cd cloud-retail-analytics-pipeline/dashboard
   pip install -r requirements.txt
   ```
3. Configure your `.env` file using `.env.example` and launch the Streamlit server:
   ```bash
   streamlit run app.py --server.port 8501 --server.address 0.0.0.0
   ```

---

## Dashboard Insights

* **Revenue & Growth Trends:** Time-series tracking of daily, monthly, and seasonal sales performance.
* **Product Performance:** Ranking of top-selling SKUs, product categories, and high-margin items.
* **Customer Insights:** Repeat purchase frequency, average order value (AOV), and geographic revenue distribution.

---

## Author

**Veluguri Jeswanth**  
* **Email:** [velugurijessu@gmail.com](mailto:velugurijessu@gmail.com)
