from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

from twitter.twitter_etl import run_twitter_etl1, run_twitter_etl2, run_twitter_etl3

default_args = {
    'owner': 'Souvik Mondal',
    'depends_on_past': False,
    'start_date': datetime(2020, 11, 8),
    'email': ['mondalsouvik480@gmail.com'],
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1)
}

dag = DAG(
    'twitter_dag',
    default_args=default_args,
    description='Our first DAG with ETL process!',
    schedule='@daily',
    tags=['etl', 'daily-run']
)

run_etl1 = PythonOperator(
    task_id='complete_twitter_etl_1',
    python_callable=run_twitter_etl1,
    dag=dag, 
)

run_etl2 = PythonOperator(
    task_id='complete_twitter_etl_2',
    python_callable=run_twitter_etl2,
    dag=dag, 
)

run_etl3 = PythonOperator(
    task_id='complete_twitter_etl_3',
    python_callable=run_twitter_etl3,
    dag=dag, 
)

run_etl1 >> [run_etl2, run_etl3]