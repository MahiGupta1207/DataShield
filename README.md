# DataShield — Cybersecurity Data Engineering Pipeline

An end-to-end Data Engineering project that collects, cleans, validates, and stores cybersecurity vulnerability data from the **CISA Known Exploited Vulnerabilities (KEV) Catalog**, with automated pipeline orchestration using Apache Airflow.

DataShield demonstrates a practical ETL workflow with data quality validation, incremental database loading, logging, error handling, SQL analytics, and workflow automation.

---

## Overview

DataShield processes publicly available cybersecurity vulnerability data to create a clean, structured, and analysis-ready dataset.

The pipeline downloads the latest CISA KEV catalog, applies data cleaning and validation, performs quality checks, and loads the processed records into MySQL. Apache Airflow automates and monitors pipeline execution.

## Architecture

```mermaid
flowchart TD
    A[CISA KEV Catalog] --> B[Data Ingestion]
    B --> C[Data Cleaning & Validation]
    C --> D[Data Quality Checks]
    D --> E[Processed CSV Dataset]
    E --> F[Incremental MySQL Loading]
    F --> G[(MySQL Database)]
    G --> H[SQL Analytics]

    I[Apache Airflow] --> J[Pipeline Orchestration]
    J --> K[run_pipeline.py]
    K --> B
```

## Pipeline Workflow

| Stage | Description |
|---|---|
| **1. Ingestion** | Downloads the latest vulnerability data from the CISA KEV catalog. |
| **2. Exploration** | Inspects dataset structure, columns, and data types. |
| **3. Cleaning** | Handles missing values and converts date columns. |
| **4. Validation** | Checks required columns, CVE formats, duplicates, and date logic. |
| **5. Quality Checks** | Runs reusable validation checks and prevents invalid data from proceeding. |
| **6. Storage** | Loads cleaned records into MySQL using incremental loading logic. |
| **7. Analytics** | Performs SQL-based analysis using aggregations, ranking, views, and stored procedures. |
| **8. Orchestration** | Automates pipeline execution and monitoring using Apache Airflow. |

## Key Features

- Automated ingestion of the latest CISA KEV dataset
- Data cleaning and preprocessing with Pandas
- Reusable data quality checks
- Missing-value handling and date validation
- Duplicate CVE detection
- CVE ID format validation
- Incremental loading into MySQL
- Logging and error handling
- Automated pipeline execution
- Apache Airflow scheduling, retries, and timeouts
- SQL analytics, views, and stored procedures

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development and automation |
| Pandas | Data processing and cleaning |
| MySQL | Structured data storage |
| SQL | Data analysis and querying |
| MySQL Connector | Python–MySQL connectivity |
| Apache Airflow | Workflow orchestration and monitoring |
| Docker | Containerized Airflow environment |
| Python Logging | Pipeline execution logs and error tracking |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control |

## Project Structure

```text
DataShield/
├── airflow/
│   ├── dags/
│   │   ├── datashield_real_pipeline.py
│   │   ├── hello_datashield.py
│   │   ├── xcom_datashield.py
│   │   └── retry_datashield.py
│   └── docker-compose.yaml
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
│   ├── ingest_data.py
│   ├── inspect_data.py
│   ├── validate_data.py
│   ├── quality_checks.py
│   ├── test_quality_checks.py
│   ├── mysql_connection.py
│   ├── load_to_mysql.py
│   └── run_pipeline.py
├── sql/
│   ├── analytics.sql
│   └── views_procedures.sql
├── logs/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.x
- MySQL Server
- Git
- Docker Desktop (for Airflow)

### 1. Clone the repository

```bash
git clone https://github.com/MahiGupta1207/DataShield.git
cd DataShield
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file using `.env.example` as a template.

Add your own MySQL connection details and configuration values.

**Never commit your `.env` file or expose database credentials.**

### 5. Run the pipeline

From the project root directory:

```bash
python src/run_pipeline.py
```

The pipeline executes the ingestion, validation, quality-check, and database-loading stages sequentially.

## Data Quality

DataShield includes reusable checks to help ensure that invalid or inconsistent records do not reach the database.

Implemented checks:

- Required column validation
- Missing-value validation
- Duplicate CVE detection
- CVE ID format validation
- Date validation
- Date logic validation

If quality checks fail, the pipeline stops instead of proceeding with invalid data.

## Database & Incremental Loading

The cleaned dataset is stored in MySQL.

The loading process uses `cveID` as a unique key and supports incremental updates through insert/update logic. This allows new vulnerability records to be inserted and existing records to be updated without blindly duplicating data.

## Airflow Orchestration

Apache Airflow is used to automate and monitor the DataShield pipeline.

The DAG supports:

- Scheduled execution
- Manual triggering
- Task monitoring through the Airflow UI
- Automatic retries
- Retry delays
- Execution timeouts
- Task logs for troubleshooting

The DAG is configured to run daily at **00:30 UTC (06:00 IST)**.

Airflow runs inside a Docker-based environment.

## Logging & Error Handling

Python logging is implemented to track pipeline execution and troubleshoot failures.

The pipeline logs:

- Pipeline start and completion
- Individual script execution
- Successful stages
- Errors and failures
- Execution timeouts

Logs are written to:

```text
logs/pipeline.log
```

If a pipeline stage fails, execution stops and subsequent stages are not executed.

## SQL Analytics

SQL is used to analyze the processed vulnerability data.

Examples of analysis include:

- Total vulnerability counts
- Vulnerabilities by vendor and product
- Ransomware-associated vulnerabilities
- Year-wise vulnerability trends
- Ranking and aggregation using window functions
- Views and stored procedures

SQL scripts are available in the `sql/` directory.

## Dataset

**Source:** [CISA Known Exploited Vulnerabilities (KEV) Catalog](https://github.com/cisagov/kev-data)

The catalog contains publicly available information about vulnerabilities known to have been exploited in the wild.

## Security

- Database credentials are stored locally in `.env`.
- `.env` is excluded from version control using `.gitignore`.
- `.env.example` provides a configuration template without real credentials.
- Credentials and secrets should never be committed to GitHub.

## Project Highlights

- Built an end-to-end ETL pipeline using Python and Pandas.
- Implemented reusable data quality checks to validate data before loading.
- Integrated MySQL for structured storage and incremental data updates.
- Automated pipeline execution using Apache Airflow.
- Used Docker to run the Airflow environment.
- Implemented logging and error handling for pipeline reliability.
- Developed SQL analytics, views, and stored procedures for data analysis.

## Future Improvements

- Data visualization dashboard
- Advanced monitoring and alerting
- Expanded automated testing
- Cloud deployment

## License & Attribution

Data source: [CISA KEV Catalog](https://github.com/cisagov/kev-data)

Refer to the source repository for dataset licensing information.
