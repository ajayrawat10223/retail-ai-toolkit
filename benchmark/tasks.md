# Benchmark Tasks

## 1. Natural Language to SQL Generation

### SQL-01
**Objective:** Generate store-wise total sales for January 2025.

**Input:**
Show the total sales amount for each store during January 2025.

**Expected Output:**
A valid SQL query using `fact_sales`, `dim_store`, and `dim_date` that calculates:
`SUM(quantity * unit_price_local)` grouped by store.

**Evaluation Criteria:**
- Correct joins
- Correct aggregation
- Correct date filtering
- No hallucinated tables or columns

---

### SQL-02
**Objective:** Find the top 10 best-selling products.

**Input:**
List the top 10 products based on total quantity sold.

**Expected Output:**
Join `fact_sales` with `dim_product`, aggregate quantity, order descending, limit 10.

---

### SQL-03
**Objective:** Monthly sales trend.

**Input:**
Show monthly sales revenue for the year 2025.

---

### SQL-04
**Objective:** Sales by payment method.

**Input:**
Calculate total revenue grouped by payment method.

---

### SQL-05
**Objective:** Returned orders.

**Input:**
List all returned orders with store name and product name.

---

# 2. Schema Mapping

### MAP-01
Map source customer fields to warehouse fields.

### MAP-02
Map product dataset from ERP to warehouse dimension.

### MAP-03
Map store master data.

### MAP-04
Map currency exchange dataset.

### MAP-05
Map sales transaction dataset to fact table.

---

# 3. Python ETL Code Review

### CR-01
Detect incorrect null handling.

### CR-02
Detect duplicate loading logic.

### CR-03
Detect inefficient loops.

### CR-04
Detect missing exception handling.

### CR-05
Detect incorrect SQL transaction handling.