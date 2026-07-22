```python
from datetime import datetime, timedelta
import pandas as pd
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook

# Define default paths and database parameters
RAW_CSV_PATH = "/tmp/input_data.csv"
STAGING_CSV_PATH = "/tmp/transformed_data.csv"
POSTGRES_CONN_ID = "postgres_default"
TARGET_TABLE = "target_table"


def extract_data():
    """Read CSV data from source."""
    df = pd.read_csv(RAW_CSV_PATH)
    # Save to staging area
    df.to_csv("/tmp/extracted_data.csv", index=False)


def transform_data():
    """Perform data transformations."""
    df = pd.read_csv("/tmp/extracted_data.csv")

    # Clean missing values
    df = df.dropna()

    # Clean and standardize column names
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # Example transformation: Add a processing timestamp
    df["processed_at"] = datetime.now()

    # Save transformed data
    df.to_csv(STAGING_CSV_PATH, index=False)


def load_data():
    """Load transformed data into PostgreSQL."""
    df = pd.read_csv(STAGING_CSV_PATH)

    # Use PostgresHook to establish connection
    pg_hook = PostgresHook(postgres_conn_id=POSTGRES_CONN_ID)
    engine = pg_hook.get_sqlalchemy_engine()

    # Load data into PostgreSQL table
    df.to_sql(
        name=TARGET_TABLE,
        con=engine,
        if_exists="append",
        index=False,
    )


default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "start_date": datetime(2023, 1, 1),
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="csv_to_postgres_etl",
    default_args=default_args,
    description="An ETL pipeline reading CSV, transforming, and loading to Postgres",
    schedule_interval="@daily",
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract_csv",
        python_callable=extract_data,
    )

    transform_task = PythonOperator(
        task_id="transform_data",
        python_callable=transform_data,
    )

    load_task = PythonOperator(
        task_id="load_to_postgres",
        python_callable=load_data,
    )

    extract_task >> transform_task >> load_task
```