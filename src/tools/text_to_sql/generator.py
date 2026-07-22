import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))

from models.gpt_client import GPTClient

client = GPTClient()

schema = """
customers(
    customer_id,
    customer_name
)

orders(
    order_id,
    customer_id,
    order_date,
    total_amount
)

products(
    product_id,
    product_name,
    price
)
"""

question = input("Enter your question: ")

prompt = f"""
You are an expert SQL developer.

Database Schema:

{schema}

User Question:
{question}

Generate only PostgreSQL SQL query.

Do not explain anything.
"""

response = client.generate(prompt)

print("\nGenerated SQL:\n")
print(response)