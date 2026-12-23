# Ecommerce-Sales-Analysis
E-Commerce Sales &amp; Profitability Analysis using Python, SQL and Data Visualization

## Project Overview

This project analyzes an E-Commerce sales dataset to understand business performance, profitability, customer purchasing patterns, and regional sales trends.

The project uses Python, SQL, SQLite, Pandas, NumPy, and Matplotlib to perform data analysis and create meaningful business visualizations.

## Project Objectives

- Analyze overall sales and profit performance.
- Identify the most profitable product categories and sub-categories.
- Analyze sales and profitability across different regions.
- Understand customer segment performance.
- Examine the relationship between discounts and profit.
- Identify sales trends over time.
- Generate meaningful business insights using SQL and Python.

## Technologies Used

- Python
- SQL
- SQLite
- Pandas
- NumPy
- Matplotlib
- VS Code

## Project Structure

```text
Ecommerce-Sales-Analysis/
│
├── Data/
│   ├── Raw/
│   └── Processed/
│
├── Database/
│   ├── ecommerce.db
│   ├── 01_database_check.sql
│   ├── 02_basic_sql_analysis.sql
│   ├── 03_aggregate_analysis.sql
│   ├── 04_advanced_sql_analysis.sql
│   └── 05_advanced_queries.sql
│
├── Output/
│   ├── Charts/
│   └── business_insights.txt
│
├── Src/
│   ├── database_setup.py
│   ├── python_sql_analysis.py
│   ├── data_cleaning.py
│   ├── data_preprocessing.py
│   ├── eda_analysis.py
│   ├── visualization.py
│   └── business_insights.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Dataset

Dataset: Sample Superstore Dataset

The dataset contains information about orders, customers, products, sales, discounts, and profits.

It includes three data files:

- Orders
- People
- Returns

The Orders dataset contains 10,194 records and 21 columns.

## Project Workflow

1. Database Setup
2. SQL Database Inspection
3. Basic SQL Analysis
4. Aggregate SQL Analysis
5. Advanced SQL Analysis
6. Python SQL Analysis
7. Data Cleaning and Preprocessing
8. Exploratory Data Analysis (EDA)
9. Data Visualization
10. Business Insights and Reporting

## Key Business Insights

The analysis produced the following results:

| Business Metric | Result |
|---|---:|
| Total Sales | 2,326,534.35 |
| Total Profit | 292,296.81 |
| Total Orders | 5,111 |
| Total Customers | 804 |
| Total Quantity Sold | 38,654 |
| Profit Margin | 12.56% |

### Additional Findings

- Technology generated the highest sales and profit among the three product categories.
- The West region recorded the highest sales.
- The Consumer segment contributed the largest share of sales.
- Copiers was the most profitable sub-category.
- Higher discount levels were often associated with lower profitability.

## Project Outputs

The project generates:

- SQLite database containing the project tables.
- SQL query analysis results.
- Cleaned and processed dataset.
- Exploratory data analysis results.
- Business visualization charts.
- Final business insights report.

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Ecommerce-Sales-Analysis.git
```

### 2. Open the Project

Open the downloaded project folder in VS Code.

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Add the Dataset

Place the original CSV files inside:

```text
Data/Raw/
```

Required files:

- orders.csv
- people.csv
- returns.csv

### 5. Run the Python Files

Run the Python scripts in the appropriate workflow order:

```bash
python Src/database_setup.py
python Src/python_sql_analysis.py
python Src/data_cleaning.py
python Src/data_preprocessing.py
python Src/eda_analysis.py
python Src/visualization.py
python Src/business_insights.py
```

Run the SQL files separately using an SQLite-compatible SQL editor.

## Conclusion

This project demonstrates how SQL and Python can be used together to analyze E-Commerce data, identify business performance patterns, and generate useful insights for data-driven decision-making.

## Author

Kunall23

## License

This project is licensed under the MIT License.
