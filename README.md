# Nassau Candy – Product Profitability & Margin Analysis

An end-to-end Data Analytics project focused on evaluating product profitability, gross profit margins, sales performance, customer contribution, and regional trends using Python, Excel, and Streamlit.

## Project Overview

This project analyzes a sample distributor dataset to identify profitable products, understand business performance, evaluate customer contribution, and highlight areas that may require further investigation.

The project includes data cleaning, exploratory data analysis, business insights, visualizations, and an interactive Streamlit dashboard.

## Business Objectives

- Analyze overall sales, costs, gross profit, and gross profit margins.
- Identify the highest and lowest-performing products.
- Compare profitability across product divisions.
- Evaluate monthly and annual business performance.
- Analyze regional and country-wise sales performance.
- Understand customer concentration and repeat customer contribution.
- Examine shipping patterns and unusual date intervals.
- Present findings through an interactive dashboard.

## Tools & Technologies

- **Python** – Data analysis and data processing
- **Pandas & NumPy** – Data cleaning and manipulation
- **Matplotlib & Seaborn** – Data visualization
- **Plotly** – Interactive charts
- **Streamlit** – Interactive dashboard development
- **Excel** – Analysis tables and reporting
- **Jupyter Notebook** – Exploratory data analysis
- **Git & GitHub** – Version control

## Project Structure

```text
Nassau_Candy_Profitability_Analysis/
│
├── dashboard/
│   ├── app.py
│   ├── a.py
│   └── app_backup.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 01_Data_Inspection.ipynb
│
├── reports/
│   └── figures/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Key Analysis & Findings

- Analyzed **10,194 transaction records** across 15 products.
- Chocolate division contributed approximately **92.88% of total revenue**.
- Overall gross margin was approximately **65.9%**.
- Sales increased by approximately **44.64% in 2025** compared with 2024.
- The top five products contributed approximately **95.06% of total gross profit**.
- Repeat customer groups contributed approximately **69.64% of gross profit**.
- Kazookles showed a comparatively low gross margin of approximately **7.69%**, making it a product worth further investigation.
- Shipping date intervals showed unusually large gaps and were identified for further data validation.

*These findings are based on the sample dataset used in this project.*

## Interactive Dashboard

The Streamlit dashboard includes:

- Business performance KPIs
- Monthly sales and gross profit trends
- Division-wise profitability
- Product-wise performance and margin analysis
- Gross margin distribution and risk indicators
- Product contribution and Pareto analysis
- Regional and country-wise analysis
- Customer contribution and repeat customer analysis
- Shipping analysis
- Factory location visualization
- Interactive filters and downloadable data

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/arpitamaurya893-coder/Nassau-Candy-Profitability-Analysis.git
```

### 2. Navigate to the project folder

```bash
cd Nassau-Candy-Profitability-Analysis
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## Project Deliverables

- Data inspection and exploratory analysis notebook
- Cleaned and processed datasets
- Excel analysis workbook
- Interactive Streamlit dashboard
- Business analysis charts and visualizations

## Project Purpose

This project demonstrates practical data analytics skills, including data preparation, exploratory analysis, business interpretation, visualization, and dashboard development.

**Author:** Arpita Maurya

**GitHub:** [Nassau Candy Profitability Analysis](https://github.com/arpitamaurya893-coder/Nassau-Candy-Profitability-Analysis)


## Dashboard Preview

### 1. Business Performance Overview
![Business Overview](screenshots/01_business_overview.png)

### 2. Sales & Profitability Trends
![Sales and Profitability](screenshots/02_sales_profitability.png)

### 3. Product-wise Profitability
![Product Profitability](screenshots/03_product_profitability.png)

### 4. Gross Margin Distribution
![Gross Margin](screenshots/04_margin_distribution.png)

### 5. Regional & Shipping Analysis
![Regional and Shipping](screenshots/05_regional_shipping.png)
