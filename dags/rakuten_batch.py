"""
Airflow DAG to run Rakuten product batch every 15 minutes.
"""

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
# import subprocess
from batch.insert_rakuten_products import main

def run_rakuten_batch():
    main()

default_args = {
    "owner": "airflow",
    "retries": 1,
}


with DAG(
    dag_id="rakuten_product_batch",
    default_args=default_args,

    # DAG becomes active from this datetime
    start_date=datetime(2026, 1, 1),

    # Run every 15 minutes
    schedule_interval="*/15 * * * *",

    # Do not backfill past runs
    catchup=False,

    # Optional but good practice
    max_active_runs=1,
) as dag:

    run_batch = PythonOperator(
        task_id="run_rakuten_product_batch",
        python_callable=run_rakuten_batch,
    )
