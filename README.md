# Retail AI Toolkit

An AI-powered Data Engineering Toolkit that demonstrates how Large Language Models (LLMs) can automate common data engineering tasks such as SQL generation, Apache Airflow DAG creation, code review, and model benchmarking.

This project was developed as a Capstone Project to explore practical applications of Generative AI in Data Engineering workflows.

---

## Features

- LLM Benchmark Runner
- Text-to-SQL Generator
- Apache Airflow DAG Generator
- AI Code Review Assistant
- Benchmark Result Export (CSV)
- Prompt Engineering Examples
- Configurable LLM Provider
- Environment-based Configuration

---

## Project Structure

```
retail-ai-toolkit/
│
├── benchmark/
│   ├── benchmark_plan.md
│   ├── benchmark_results.csv
│   ├── prompts.md
│   └── tasks.md
│
├── proof/
│
├── src/
│   ├── benchmark/
│   ├── config/
│   ├── models/
│   ├── tools/
│   └── utils/
│
├── warehouse/
│
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

---

# Tech Stack

- Python
- Google Gemini API
- OpenAI SDK (supported)
- Apache Airflow
- PostgreSQL
- SQLAlchemy
- Pandas
- dotenv

---

# AI Modules

## 1. LLM Benchmark Runner

Compares LLM responses across predefined prompts and records:

- Response
- Latency
- Category
- Model

Results are exported as CSV.

---

## 2. Text-to-SQL Generator

Converts natural language questions into SQL queries.

Example:

**Input**

```
Show total sales by city.
```

**Output**

```sql
SELECT city,
SUM(total_sales)
FROM sales
GROUP BY city;
```

---

## 3. Apache Airflow DAG Generator

Automatically generates Airflow DAG boilerplate from user requirements.

Example use cases:

- Daily ETL Pipeline
- Data Warehouse Loading
- Scheduled Jobs

---

## 4. AI Code Review Assistant

Reviews Python code and provides suggestions related to:

- Code Quality
- Readability
- Best Practices
- Performance Improvements

---

# Benchmark

Benchmark results are stored inside:

```
benchmark/benchmark_results.csv
```

Evaluation includes:

- Response Time
- Prompt Category
- Generated Output

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Move inside project

```bash
cd retail-ai-toolkit
```

Create virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

Example:

```env
GEMINI_API_KEY=your_api_key_here

# Optional
OPENAI_API_KEY=your_api_key_here
```

---

# Running the Project

Example:

```bash
python src/main.py
```

Or run individual modules as required.

---

# Dependencies

See:

```
requirements.txt
```

---

# Future Improvements

- Support multiple LLM providers
- Streamlit Web Interface
- Docker Support
- Vector Database Integration
- RAG Pipeline
- Agentic Workflow
- Automatic Prompt Evaluation

---


# License

This project is intended for educational and learning purposes.