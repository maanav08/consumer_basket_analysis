# Consumer Basket Analysis Project 🛒📊

## Overview
This project provides a **comprehensive analysis of supermarket sales data**, leveraging advanced data analytics, feature engineering, clustering, and forecasting techniques. The goal is to extract actionable insights about customer behavior, product performance, and sales trends while demonstrating **technical proficiency in Python, data visualization, and interactive dashboarding**.

The analysis covers:
- **Exploratory Data Analysis (EDA):** Understand patterns in sales, branches, and products.
- **Customer Segmentation:** Use KMeans clustering to identify distinct customer segments.
- **Sales Forecasting:** Predict future sales using **Prophet**, a time-series forecasting model.
- **Interactive Dashboard:** Visualize data dynamically using **Streamlit** and **Plotly**.
- **Research-Oriented Insights:** Derive actionable conclusions on sales patterns, peak hours, and branch performance.


---

## Project Structure

consumer_basket_analysis/
├── data/
│ ├── customer_segments.csv
│ ├── forecast.csv
│ └── processed_data.csv
├── dashboard.py
├── consumer_basket_analysis.ipynb
└── supermarket_sales.csv


**Notes:**
- The `venv/` folder is excluded from version control.
- The notebook contains all preprocessing, EDA, clustering, and forecasting code.
- The dashboard allows interactive visualization of sales, trends, and customer segments.

---

## Dataset Description

The dataset is derived from supermarket sales and contains the following features:

| Column Name        | Type    | Description |
|-------------------|---------|-------------|
| invoice_id         | object  | Unique transaction ID |
| branch             | object  | Branch of the supermarket |
| city               | object  | City where the branch is located |
| customer_type      | object  | Type of customer (Member/Normal) |
| gender             | object  | Gender of the customer |
| product_line       | object  | Category of product purchased |
| unit_price         | float   | Price per unit of product |
| quantity           | int     | Number of units purchased |
| tax_5pct           | float   | Tax applied (5%) |
| total              | float   | Total transaction amount |
| payment            | object  | Payment method (Cash, Credit, E-wallet) |
| date               | date    | Transaction date |
| time               | time    | Transaction time |
| gross_income       | float   | Profit earned per transaction |
| rating             | float   | Customer feedback rating |

---

## Methodology & Key Steps

### 1. Data Cleaning & Feature Engineering
- Standardized column names and corrected data types.
- Extracted **hour_of_day** and **day_of_week** from timestamps to analyze temporal patterns.
- Calculated **profit_margin** per transaction to study profitability.
- Handled missing values and ensured dataset integrity.

### 2. Exploratory Data Analysis (EDA)
- Analyzed **total sales by branch** and **product line**.
- Identified **peak sales hours** and **payment preferences**.
- Visualized **sales trends over time**.
- Created correlation heatmaps for feature interactions.
- Applied **research-level insights** to interpret results:
  - Branches in high-traffic areas outperform others.
  - Premium product lines show higher profit margins despite fewer transactions.

### 3. Customer Segmentation
- Aggregated customer-level features: total spend, number of purchases, quantity purchased.
- Standardized numeric features and applied **KMeans clustering**.
- Identified **distinct customer segments**:
  - High-spending loyal members
  - Frequent but low-spending customers
  - Occasional shoppers
- Visualized clusters using scatter plots and centroids to showcase **behavioral segmentation**.

### 4. Sales Forecasting
- Aggregated daily sales and trained a **Prophet time-series model**.
- Forecasted **next 30 days** of sales with trend and seasonality components.
- Plotted predictions to highlight **expected growth and peak periods**.

### 5. Interactive Dashboard
- Built with **Streamlit** for dynamic exploration:
  - **Sales by branch** and **product line**
  - **Hourly sales trends**
  - **Profit margin distribution**
  - **Heatmap of feature correlations**
  - Integrated **forecasted sales** for planning and decision-making.
- Dashboard demonstrates **full-stack analytics capability** from data processing to user interface.

---

## Technical Highlights & Skills Demonstrated
- **Data Cleaning & Feature Engineering:** Pandas, NumPy
- **Visualization:** Seaborn, Matplotlib, Plotly
- **Clustering & Segmentation:** Scikit-learn (KMeans), StandardScaler
- **Time-Series Forecasting:** Prophet
- **Interactive Dashboarding:** Streamlit
- **Research-Oriented Insights:** Derived actionable conclusions from patterns and correlations
- **Version Control & Project Management:** Git & GitHub

---

## Usage

1. Clone the repository:

```bash
git clone <repository-url>
cd consumer_basket_analysis
```
2.Install dependencies:
```bash
pip install -r requirements.txt
```

3.Run the notebook for full analysis
```bash
jupyter notebook consumer_basket_analysis.ipynb
```

4.Run the dashboard
```bash
streamlit run dashboard.py
```
## Future Enhancements
Incorporate market basket analysis for product association rules.
Predict customer churn using historical purchase patterns.
Include geospatial analysis for branch optimization.
Apply automated hyperparameter tuning for KMeans and forecasting models.

## Conclusion
This project provides a complete data analysis pipeline from raw data to interactive insights. It highlights my skills in data processing, analytics, visualization, clustering, forecasting, and dashboarding, demonstrating an ability to turn complex datasets into actionable business intelligence.

Author: Maanav Raj Singh Ahluwalia
Email: maanavraj08@gmail.com
