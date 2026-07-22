# Benchmark Plan

## Objective

The objective of this benchmark is to evaluate four Large Language Models (LLMs) on representative Data Engineering tasks for Meridian Retail Group. The benchmark compares the models on SQL generation, schema mapping, and Python ETL code review to determine which model is most suitable for internal data engineering tools based on quality, latency, and cost.

---

## Models Under Evaluation

- OpenAI GPT-4o
- Anthropic Claude 3.5
- AWS Bedrock Titan
- Llama

---

## Benchmark Task Categories

### 1. Natural Language to SQL Generation

**Purpose**

Evaluate how accurately each model converts natural language business questions into SQL queries using the retail dimensional warehouse schema.

**Planned Tasks**

- SQL-01
- SQL-02
- SQL-03
- SQL-04
- SQL-05

---

### 2. Schema Mapping

**Purpose**

Evaluate how accurately each model maps fields between two differently structured retail source datasets into the target warehouse schema.

**Planned Tasks**

- MAP-01
- MAP-02
- MAP-03
- MAP-04
- MAP-05

---

### 3. Python ETL Code Review

**Purpose**

Evaluate how accurately each model identifies correctness, logic, performance, data quality, and coding issues in Python ETL scripts containing intentionally planted bugs.

**Planned Tasks**

- CR-01
- CR-02
- CR-03
- CR-04
- CR-05

---

## Benchmark Task Template

Every benchmark task will contain the following information:

- Task ID
- Objective
- Input
- Expected Output
- Evaluation Criteria

---

## Scoring Method

Each benchmark task will be evaluated using the following criteria:

- Correctness
- Completeness
- Hallucination (non-existent tables, columns, or logic)
- Clarity of explanation
- Latency
- Approximate cost per API call

Scores will be recorded for every model and compared across all benchmark tasks.

---

## Test Execution Plan

- Execute every benchmark task against all four LLMs.
- Execute each task multiple times to account for response variability.
- Record response latency for every execution.
- Record approximate API cost for every execution.
- Evaluate responses using the defined scoring criteria.
- Prepare a benchmark report summarizing observations, strengths, weaknesses, and the final recommendation.