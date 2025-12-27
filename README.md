# 📊 Large Scale Retail Data Analysis Pipeline

![Python](https://img.shields.io/badge/Python-3.x-blue.svg) ![Pandas](https://img.shields.io/badge/Library-Pandas-150458.svg) ![Status](https://img.shields.io/badge/Status-Completed-success.svg)

A high-performance data simulation and analysis project designed to process **1 Million rows** of retail transaction data. This tool calculates detailed financial metrics (Revenue vs. Cost vs. Profit) and visualizes business performance trends.

## 🚀 Project Overview

In the real world, processing millions of transaction logs requires efficient algorithms. This project simulates that environment by:
1.  **Generating Big Data**: Creating a realistic dataset (1M+ rows) with complex pricing logic (Cost of Goods Sold simulation).
2.  **Financial Modeling**: Calculating Profit, Loss, and Margin per transaction.
3.  **Data Visualization**: Producing a grouped bar chart to compare Revenue vs. Net Profit monthly.

## 📂 Key Features

* **Mock Data Generator**: Uses `NumPy` vectorization to generate 1 million rows in seconds.
* **Profitability Logic**: Simulates real-world scenarios where products have dynamic costs (COGS) and varying profit margins.
* **Performance**: Optimized `Pandas` usage to handle large CSV files (approx. 50-80MB) efficiently.
* **Automated Reporting**: Exports a clean CSV dataset and a high-resolution financial dashboard image.

## 🛠️ Tech Stack

* **Language**: Python 3.10+
* **Data Processing**: Pandas, NumPy
* **Visualization**: Matplotlib
* **Environment**: Visual Studio Code

## ⚙️ Installation & Usage

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/aldhin45/retail-sales-analytics.git](https://github.com/aldhin45/retail-sales-analytics.git)
    cd retail-sales-analytics
    ```

2.  **Install Requirements**
    ```bash
    pip install pandas numpy matplotlib
    ```

3.  **Step 1: Generate the Data**
    Run the script to create the dummy dataset (`big_sales_data.csv`).
    ```bash
    python generate_data.py
    ```

4.  **Step 2: Analyze the Data**
    Run the analysis script to process the data and generate charts.
    ```bash
    python analyze.py
    ```

## 📊 Result Preview

### Financial Dashboard (Output)
The script generates a grouped bar chart comparing **Total Revenue (Omzet)** and **Net Profit (Keuntungan)**.

![Financial Dashboard](financial_report.png)
*(Note: Run the script to generate this image locally)*

### Sample Terminal Output
```text
=== LAPORAN AKHIR TAHUN ===
Total Omzet  : Rp 215,400,000,000
Total Profit : Rp 43,080,000,000
Margin Profit: 20.00%
