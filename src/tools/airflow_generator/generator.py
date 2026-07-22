import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from models.gpt_client import GPTClient


client = GPTClient()


prompt = """
Generate an Apache Airflow DAG.

Requirements:

Read CSV

Transform data

Load into PostgreSQL

Use PythonOperator

Return only Python code.
"""

response = client.generate(prompt)

print(response)

with open("warehouse/generated_dag.py", "w", encoding="utf-8") as f:
    f.write(response)

print("\nDAG saved to warehouse/generated_dag.py")