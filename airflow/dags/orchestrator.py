import sys
import os
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

sys.path.insert(0, "/opt/airflow")
from api_request import mock_fetch_data, print_data
from insert_records import ingest_data

dag = DAG(
    'orchestrator',
    default_args={
        'owner': 'airflow',
        'depends_on_past': False,
        'email_on_failure': False,
        'email_on_retry': False,
        'retries': 1,
        'retry_delay': timedelta(minutes=5),
    },
    description='A simple orchestrator DAG for fetching and printing stock data',
    schedule=timedelta(minutes=5),
    start_date=datetime(2023, 1, 1),
    catchup=False,
)                       

with dag:
    #task 1
    fetch_data_task = PythonOperator(
        task_id='fetch_data',
        python_callable=mock_fetch_data,
    )

    #task 2
    ingest_data_task = PythonOperator(
        task_id='ingest_data',
        python_callable=ingest_data,
        op_args=[fetch_data_task.output],
        )       

    dbt_run_task = DockerOperator(
        task_id='transform_data',
        image='weather-dbt:1.11.11-postgres',
        api_version='auto',
        auto_remove='success',
        command='dbt run --profiles-dir /opt/dbt',
        docker_url='unix://var/run/docker.sock',
        environment={
            'DBT_PROFILES_DIR': '/opt/dbt',
            'DBT_TARGET': 'dev',
            'DBT_USER': os.getenv('DBT_USER', 'postgres'),
            'DBT_PASSWORD': os.getenv('DBT_PASSWORD'),
            'DBT_HOST': os.getenv('DBT_HOST', 'db'),
            'DBT_PORT': os.getenv('DBT_PORT', '5432'),
            'DBT_DBNAME': os.getenv('DBT_DBNAME', 'finance_data'),
        },
        mount_tmp_dir=False,
        network_mode='weather-data-project_my_network',
        working_dir='/opt/dbt',
        mounts=[
            Mount(
                source=os.getenv('DBT_PROJECT_HOST_PATH', '/opt/airflow/dbt'),
                target='/opt/dbt',
                type='bind',
            ),
        ],
    )
    #task 3
    print_data_task = PythonOperator(
        task_id='print_data',
        python_callable=print_data,
        op_args=[fetch_data_task.output],
    )
    #task 3
   
    fetch_data_task >> ingest_data_task >> dbt_run_task >> print_data_task