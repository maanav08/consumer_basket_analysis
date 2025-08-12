# dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from prophet import Prophet

# ==============================
# 1️⃣ Load Dataset
# ==============================
@st.cache_data
def load_data():
    df = pd.read_csv("supermarket_sales.csv")
    
    # Clean column names
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('%','pct')

    # Convert date and time
    df['date'] = pd.to_datetime(df['date'])
    df['hour_of_day'] = pd.to_datetime(df['time'], errors='coerce').dt.hour
    df['day_of_week'] = df['date'].dt.day_name()
    
    # Profit margin
    df['profit_margin'] = df['gross_income'] / df['sales']

    return df

df = load_data()

# ==============================
# 2️⃣ Streamlit Layout
# ==============================
st.title("🛒 Supermarket Sales Dashboard (Enhanced)")
st.write("Interactive dashboard with customer segmentation, top products, and sales forecast.")

# ==============================
# 3️⃣ Filters
# ==============================
branch_options = df['branch'].unique()
branch_filter = st.sidebar.multiselect("Select Branch", branch_options, default=branch_options)

payment_options = df['payment'].unique()
payment_filter = st.sidebar.multiselect("Select Payment Method", payment_options, default=payment_options)

product_options = df['product_line'].unique()
product_filter = st.sidebar.multiselect("Select Product Line", product_options, default=product_options)

filtered_df = df[
    (df['branch'].isin(branch_filter)) &
    (df['payment'].isin(payment_filter)) &
    (df['product_line'].isin(product_filter))
]

# ==============================
# 4️⃣ Key Metrics
# ==============================
st.metric("Total Sales", f"${filtered_df['sales'].sum():,.0f}")
st.metric("Average Profit Margin", f"{filtered_df['profit_margin'].mean():.2%}")
st.metric("Number of Transactions", f"{filtered_df.shape[0]}")

# ==============================
# 5️⃣ Visualizations
# ==============================
# 5a: Sales by Branch
fig_branch = px.bar(filtered_df.groupby('branch')['sales'].sum().reset_index(),
                    x='branch', y='sales', color='branch', title="Total Sales by Branch")
st.plotly_chart(fig_branch, use_container_width=True)

# 5b: Sales by Product Line
fig_product = px.bar(filtered_df.groupby('product_line')['sales'].sum().reset_index(),
                     x='product_line', y='sales', color='product_line', title="Total Sales by Product Line")
st.plotly_chart(fig_product, use_container_width=True)

# 5c: Hourly Sales Trend
hourly_sales = filtered_df.groupby('hour_of_day')['sales'].sum().reset_index()
fig_hour = px.line(hourly_sales, x='hour_of_day', y='sales', markers=True, title="Hourly Sales Trend")
st.plotly_chart(fig_hour, use_container_width=True)

# 5d: Profit Margin Distribution
fig_pm = px.histogram(filtered_df, x='profit_margin', nbins=20, title="Profit Margin Distribution")
st.plotly_chart(fig_pm, use_container_width=True)

# 5e: Heatmap (Branch vs Product Line)
heatmap_data = filtered_df.pivot_table(values='sales', index='branch', columns='product_line', aggfunc='sum', fill_value=0)
fig, ax = plt.subplots(figsize=(8,4))
sns.heatmap(heatmap_data, annot=True, fmt=".0f", cmap="YlGnBu", ax=ax)
plt.title("Sales Heatmap (Branch vs Product Line)")
st.pyplot(fig)

# ==============================
# 6️⃣ Customer Segmentation (KMeans)
# ==============================
customer_df = df.groupby(['customer_type', 'gender']).agg({
    'sales':'sum',
    'invoice_id':'count',
    'quantity':'sum'
}).reset_index().rename(columns={'invoice_id':'num_purchases'})

scaler = StandardScaler()
customer_scaled = scaler.fit_transform(customer_df[['sales','num_purchases','quantity']])

kmeans = KMeans(n_clusters=3, random_state=42)
customer_df['cluster'] = kmeans.fit_predict(customer_scaled)

fig_cluster = px.scatter_3d(customer_df, x='sales', y='num_purchases', z='quantity',
                            color='cluster', symbol='customer_type', size='sales',
                            title="Customer Segmentation (3D Cluster)")
st.plotly_chart(fig_cluster, use_container_width=True)

# ==============================
# 7️⃣ Top Selling Products per Branch
# ==============================
top_products = filtered_df.groupby(['branch','product_line'])['sales'].sum().reset_index()
fig_top = px.bar(top_products, x='product_line', y='sales', color='branch', barmode='group',
                 title="Top Selling Products per Branch")
st.plotly_chart(fig_top, use_container_width=True)

# ==============================
# 8️⃣ Rolling 7-Day Sales Forecast (Prophet)
# ==============================
daily_sales = df.groupby('date')['sales'].sum().reset_index()
daily_sales = daily_sales.rename(columns={'date':'ds','sales':'y'})

model = Prophet()
model.fit(daily_sales)
future = model.make_future_dataframe(periods=30)
forecast = model.predict(future)

fig_forecast = px.line(forecast, x='ds', y='yhat', title="Sales Forecast (Next 30 Days)")
st.plotly_chart(fig_forecast, use_container_width=True)
