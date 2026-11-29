from airflow.sdk import dag, task
from datetime import datetime
@dag(
    dag_id="hello_datashield",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
)
def hello_datashield():
    @task
    def say_hello():
        print("Hello from DataShield Airflow!")
    say_hello()
hello_datashield()