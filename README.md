# DataShield — Cybersecurity Data Engineering Pipeline

DataShield is an end-to-end Data Engineering project that ingests cybersecurity vulnerability data from the **CISA Known Exploited Vulnerabilities (KEV) Catalog**, processes and validates it, stores it in MySQL, and automates pipeline execution using Apache Airflow.

The project demonstrates core Data Engineering concepts including ETL pipelines, data quality checks, incremental database loading, logging, error handling, workflow orchestration, and SQL analytics.

## Project Overview

DataShield transforms publicly available vulnerability data into a structured dataset that can be used for cybersecurity analysis.

### Key Features

- Automated ingestion of the latest CISA KEV dataset
- Data cleaning and preprocessing using Pandas
- Data validation and quality checks
- Duplicate CVE detection and validation
- Date validation and missing-value handling
- Incremental loading into MySQL
- Logging and error handling
- Automated pipeline execution
- Apache Airflow orchestration with retries and execution timeouts
- SQL analytics, views, and stored procedures

## Architecture

```text
             CISA KEV Catalog
                    |
                    v
             Data Ingestion
             (ingest_data.py)
                    |
                    v
          Data Cleaning & Validation
             (validate_data.py)
                    |
                    v
            Data Quality Checks
            (quality_checks.py)
                    |
                    v
             Cleaned CSV Dataset
                    |
                    v
          Incremental MySQL Loading
            (load_to_mysql.py)
                    |
                    v
              MySQL Database
                    |
                    v
              SQL Analytics


        Apache Airflow Orchestration
                    |
                    v
            run_pipeline.py
                    |
        Executes pipeline stages
```

## Pipeline Workflow

1. **Ingestion:** Download the latest vulnerability dataset from the CISA KEV repository.
2. **Exploration:** Inspect the dataset structure, columns, and data types.
3. **Cleaning:** Handle missing values and convert date columns.
4. **Validation:** Check required columns, CVE formats, duplicate records, and date logic.
5. **Data Quality:** Run reusable quality checks and stop processing if checks fail.
6. **Storage:** Load cleaned records into MySQL using incremental loading logic.
7. **Logging:** Record pipeline execution, successful stages, and failures.
8. **Orchestration:** Execute the pipeline through Apache Airflow.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Pandas | Data processing and cleaning |
| MySQL | Structured data storage |
| SQL | Data analysis and querying |
| MySQL Connector | Python–MySQL connectivity |
| Apache Airflow | Workflow orchestration |
| Docker | Containerized Airflow environment |
| Python Logging | Pipeline logs and error tracking |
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

## Running the Pipeline

### Prerequisites

- Python
- MySQL Server
- Git
- Docker Desktop (for Airflow orchestration)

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

Create a local `.env` file using `.env.example` as the template.

Add your own database connection credentials and configuration. Do not commit your `.env` file.

### 5. Run the complete pipeline

From the project root:

```bash
python src/run_pipeline.py
```

The pipeline executes ingestion, validation, quality checks, and MySQL loading sequentially.

## Data Quality

DataShield implements reusable data quality checks to help prevent invalid data from reaching the database.

Checks include:

- Required column validation
- Missing-value checks
- Duplicate CVE detection
- CVE ID format validation
- Date validation
- Date logic validation

If data quality checks fail, the pipeline stops instead of continuing with invalid data.

## Database & Incremental Loading

Processed vulnerability records are stored in MySQL.

The loading process uses the CVE ID as a unique key and supports incremental updates, allowing existing records to be updated and new records to be inserted without blindly duplicating data.

## Airflow Orchestration

DataShield's pipeline is orchestrated using Apache Airflow.

The Airflow DAG includes:

- Scheduled pipeline execution
- Task monitoring through the Airflow UI
- Task retries
- Retry delays
- Execution timeouts
- Task logs for troubleshooting

The DAG is configured for daily execution at **00:30 UTC (06:00 IST)**.

The pipeline can also be triggered manually through the Airflow UI.

## Logging & Error Handling

Python logging is used to track pipeline execution.

The pipeline records:

- Pipeline start and completion
- Individual script execution
- Successful pipeline stages
- Errors and failures
- Execution timeouts

Logs are written to `logs/pipeline.log`.

The pipeline stops when a stage fails, preventing subsequent stages from executing after an error.

## SQL Analytics

SQL queries are used to explore and analyze vulnerability data, including:

- Total vulnerability counts
- Vulnerabilities by vendor and product
- Ransomware-associated vulnerabilities
- Year-wise vulnerability trends
- Ranking and aggregation using SQL window functions
- Views and stored procedures

## Dataset

**Source:** [CISA Known Exploited Vulnerabilities Catalog](https://github.com/cisagov/kev-data)

The dataset contains publicly available information about vulnerabilities known to have been exploited in the wild.

## Security

- Database credentials are stored locally in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- `.env.example` provides a configuration template without real credentials.
- Credentials and other secrets should never be committed to the repository.

## Project Status

| Component | Status |
|---|---|
| Data ingestion | Completed |
| Data cleaning | Completed |
| Data validation | Completed |
| Reusable data quality checks | Completed |
| MySQL integration | Completed |
| Incremental loading | Completed |
| SQL analytics | Completed |
| Logging and error handling | Completed |
| Pipeline automation | Completed |
| Airflow orchestration | Implemented and tested |

## Future Improvements

- Data visualization dashboard
- Advanced monitoring and alerting
- Expanded automated testing
- Cloud deployment

## License & Attribution

Data source: [CISA KEV Catalog](https://github.com/cisagov/kev-data).

Refer to the source repository for dataset licensing information.
