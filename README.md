# Indian E-Commerce Sales & Profit Analysis

## Project Overview
This end-to-end data analytics project analyzes 2 years of Indian e-commerce sales data (2025–2026) to understand why overall profit margins were shrinking despite strong revenue growth. The project covers data cleaning in Python, exploratory data analysis (EDA), SQL business queries, and an interactive Power BI dashboard.

![Dashboard Preview](dashboard_preview.png)

## Tools Used
- **Python (Pandas, Matplotlib, Seaborn):** Data cleaning, feature engineering, and visualizations
- **SQL (SQLite):** Business KPI calculations and category/regional analysis
- **Power BI:** Interactive 1-page executive dashboard with DAX measures and slicers

## Key Metrics
- **Total Sales:** ₹22.36M
- **Total Profit:** ₹1.87M
- **Overall Profit Margin:** 8.35%
- **Total Orders:** 1,171

## Key Findings & Recommendations
1. **Heavy Discounts Cause Losses:** Discounts above 20% consistently result in negative average profit per order, especially in Furniture and Electronics. Capping standard discounts at 15% can protect margins.
2. **Festive Season Peak:** Sales spike sharply in October and November (Diwali season). Inventory and logistics should be scaled up ahead of Q4.
3. **Payment Trends:** UPI leads in order volume, followed by Cash on Delivery (COD). Encouraging prepaid UPI orders with small incentives can help reduce COD return rates.

## Project Files
- `indian_ecommerce_sales_raw.csv` – Raw dataset with intentional data quality issues
- `cleaning.py` – Python script to handle duplicates, nulls, currency symbols, and mixed dates
- `cleaned_ecommerce_sales.csv` – Cleaned dataset used for analysis
- `eda.py` – Python script generating 5 business charts
- `analysis_queries.sql` & `run_sql.py` – 8 SQL queries executed via SQLite
- `Ecommerce_Dashboard.pbix` – Interactive Power BI dashboard