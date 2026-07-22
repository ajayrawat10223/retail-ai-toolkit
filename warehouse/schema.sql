-- =====================================================
-- Retail Data Platform
-- Data Warehouse Schema
-- PostgreSQL 17
-- Snowflake Compatible Design
-- =====================================================

CREATE SCHEMA IF NOT EXISTS retail_dw;

SET search_path TO retail_dw;

--------------------------------------------------------
-- Drop Existing Tables
--------------------------------------------------------

DROP TABLE IF EXISTS fact_sales CASCADE;
DROP TABLE IF EXISTS dim_currency CASCADE;
DROP TABLE IF EXISTS dim_date CASCADE;
DROP TABLE IF EXISTS dim_store CASCADE;
DROP TABLE IF EXISTS dim_product CASCADE;
DROP TABLE IF EXISTS etl_load_log CASCADE;

--------------------------------------------------------
-- Product Dimension
--------------------------------------------------------

CREATE TABLE dim_product (

    product_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    product_sku VARCHAR(20) NOT NULL,

    product_name VARCHAR(100) NOT NULL,

    category VARCHAR(50),

    brand VARCHAR(50),

    unit_cost NUMERIC(10,2),

    effective_from DATE NOT NULL,

    effective_to DATE,

    is_current BOOLEAN NOT NULL DEFAULT TRUE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

--------------------------------------------------------
-- Store Dimension
--------------------------------------------------------

CREATE TABLE dim_store (

    store_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    store_id VARCHAR(20) NOT NULL UNIQUE,

    store_name VARCHAR(100) NOT NULL,

    city VARCHAR(50),

    region VARCHAR(50),

    country VARCHAR(50),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

--------------------------------------------------------
-- Date Dimension
--------------------------------------------------------

CREATE TABLE dim_date (

    date_key INTEGER PRIMARY KEY,

    full_date DATE NOT NULL UNIQUE,

    year INTEGER,

    quarter INTEGER,

    month INTEGER,

    month_name VARCHAR(20),

    week INTEGER,

    day INTEGER,

    day_name VARCHAR(20)

);

--------------------------------------------------------
-- Currency Dimension
--------------------------------------------------------

CREATE TABLE dim_currency (

    currency_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    currency_code VARCHAR(10) NOT NULL,

    exchange_rate NUMERIC(18,6) NOT NULL,

    effective_date DATE NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT uq_currency_date
        UNIQUE(currency_code, effective_date)

);

--------------------------------------------------------
-- Sales Fact
--------------------------------------------------------

CREATE TABLE fact_sales (

    sales_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    order_id VARCHAR(30) NOT NULL UNIQUE,

    product_key INTEGER NOT NULL,

    store_key INTEGER NOT NULL,

    date_key INTEGER NOT NULL,

    currency_key INTEGER NOT NULL,

    customer_id VARCHAR(30),

    quantity INTEGER,

    unit_price_local NUMERIC(10,2),
    
    unit_price_eur NUMERIC(10,2),

    return_flag BOOLEAN,

    payment_method VARCHAR(30),

    source_file VARCHAR(200),

    load_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_product
        FOREIGN KEY (product_key)
        REFERENCES dim_product(product_key),

    CONSTRAINT fk_store
        FOREIGN KEY (store_key)
        REFERENCES dim_store(store_key),

    CONSTRAINT fk_date
        FOREIGN KEY (date_key)
        REFERENCES dim_date(date_key),

    CONSTRAINT fk_currency
        FOREIGN KEY (currency_key)
        REFERENCES dim_currency(currency_key)

);

--------------------------------------------------------
-- ETL Load Log
--------------------------------------------------------

CREATE TABLE etl_load_log (

    load_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    file_name VARCHAR(255) NOT NULL UNIQUE,

    rows_loaded INTEGER,

    load_status VARCHAR(30),

    started_at TIMESTAMP,

    completed_at TIMESTAMP,

    remarks TEXT

);