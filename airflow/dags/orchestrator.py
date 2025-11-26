from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from api-request.insert_records import main

def safe_main():
    return main()

default_args = {
    'description': 'Orchestrator DAG for weather data pipeline',
    'start_date': datetime(2025, 11, 26),
    'catchup': False,
}

dag = DAG(
    dag_id='weather-data-orchestrator',
    default_args= default_args,
    schedule=timedelta(minutes=1),
)

with dag:
    # task1
    task1 = PythonOperator(
        task_id='fetch_weather_data',
        python_callable= safe_main,
    )
    # task2
    # task3