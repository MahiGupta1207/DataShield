from airflow.sdk import dag, task
from datetime import datetime, timedelta
@dag(
    dag_id="datashield_real_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="30 0 * * *",
    catchup=False
)
def datashield_real_pipeline():
    @task(
        retries=1,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=60)
    )
    def run_datashield():

        import subprocess

        result = subprocess.run(
            ["python", "/opt/airflow/src/run_pipeline.py"],
            capture_output=True,
            text=True
        )
        print(result.stdout)
        if result.returncode != 0:
            print(result.stderr)
            raise Exception("DataShield pipeline failed")
    run_datashield()
datashield_real_pipeline()