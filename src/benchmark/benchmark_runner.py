import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from models.gpt_client import GPTClient
from utils.csv_writer import write_csv


PROMPTS = [
    ("ETL", "Explain ETL in 3 bullet points."),
    ("SQL", "Write SQL to find the top 5 customers by sales."),
    ("Python", "Write a Python function to remove duplicates from a list."),
    ("Airflow", "Generate an Airflow DAG for loading CSV into PostgreSQL."),
    ("Data Warehouse", "Explain Star Schema in simple words."),
    ("Data Quality", "List five data quality checks."),
    ("SCD", "Explain SCD Type 2."),
    ("Optimization", "How can SQL queries be optimized?"),
    ("Pipeline", "Explain an ETL pipeline architecture."),
    ("Monitoring", "Best practices for monitoring data pipelines.")
]


def main():
    client = GPTClient()
    rows = []

    print("=" * 70)
    print("Running Benchmark")
    print("=" * 70)

    for category, prompt in PROMPTS:

        print(f"\nRunning : {category}")

        start = time.time()

        answer = client.generate(prompt)

        latency = round(time.time() - start, 2)

        rows.append([
            "Gemini",
            category,
            latency,
            answer.replace("\n", " ")
        ])

        print(f"Completed ({latency} sec)")

    write_csv(
        "benchmark/benchmark_results.csv",
        ["Model", "Category", "Latency", "Response"],
        rows
    )

    print("\n")
    print("=" * 70)
    print("Benchmark Finished")
    print("=" * 70)
    print("CSV Saved : benchmark/benchmark_results.csv")


if __name__ == "__main__":
    main()