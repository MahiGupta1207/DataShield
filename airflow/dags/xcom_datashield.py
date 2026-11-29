from airflow.sdk import dag, task
from datetime import datetime
@dag(
    dag_id="xcom_datashield",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
)
def xcom_datashield():
    @task
    def extract():
        data = 1782
        print("Extracted records:", data)
        return data
    @task
    def clean(data):
        print("Received records:", data)
        print("Cleaning data...")
    data = extract()
    clean(data)
xcom_datashield()