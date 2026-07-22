# Benchmark Prompts

This document contains the prompts used to evaluate different Large Language Models (LLMs).

---

# SQL Generation

## SQL-01

Generate a PostgreSQL query for the following request.

Database Schema:
- fact_sales
- dim_product
- dim_store
- dim_date
- dim_currency

Question:

Show the total sales amount for each store during January 2025.

---

## SQL-02

Generate a PostgreSQL query.

Question:

List the top 10 products based on total quantity sold.

---

## SQL-03

Generate a PostgreSQL query.

Question:

Show monthly sales revenue for the year 2025.

---

## SQL-04

Generate a PostgreSQL query.

Question:

Calculate total revenue grouped by payment method.

---

## SQL-05

Generate a PostgreSQL query.

Question:

List all returned orders with store name and product name.

---

# Schema Mapping

## MAP-01

Map the customer source schema to the warehouse schema.

Return the mapping in table format.

---

## MAP-02

Map the ERP product dataset to the warehouse product dimension.

---

## MAP-03

Map the Store Master dataset to dim_store.

---

## MAP-04

Map the Currency dataset to dim_currency.

---

## MAP-05

Map the Sales Transaction dataset to fact_sales.

---

# Python ETL Code Review

## CR-01

Review the ETL script and identify null handling issues.

---

## CR-02

Review the ETL script and identify duplicate loading issues.

---

## CR-03

Review the ETL script and identify performance issues.

---

## CR-04

Review the ETL script and identify exception handling issues.

---

## CR-05

Review the ETL script and identify SQL transaction issues.