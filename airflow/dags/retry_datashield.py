from airflow.sdk import dag, task
from datetime import datetime, timedelta
@dag(
    dag_id="retry_datashield",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
)
def retry_datashield():
    @task(retries=2, retry_delay=timedelta(seconds=10))
    def my_task():
        print("Task executed successfully!")
    my_task()
retry_datashield()