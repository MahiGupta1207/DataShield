from airflow.sdk import dag, task
from datetime import datetime
@dag(
    dag_id="datashield_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
)
def datashield_pipeline():
    @task
    def extract():
        print("Extracting vulnerability data...")
    @task
    def clean():
        print("Cleaning vulnerability data...")
    @task
    def load():
        print("Loading data into database...")
    task1 = extract()
    task2 = clean()
    task3 = load()
    task1 >> task2 >> task3
datashield_pipeline()