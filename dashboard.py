import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

DB_HOST = "retail-db.cz2u8w2suqeb.ap-south-1.rds.amazonaws.com"
DB_PORT = "5432"
DB_NAME = "retaildb"
DB_USER = "postgres"
DB_PASSWORD = "Jeswanth9888"

st.set_page_config(page_title="Online Retail Analytics", layout="wide")

@st.cache_data
def load_data():
    engine = create_engine(f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")
    df = pd.read_sql("SELECT * FROM retail_transactions", engine)
    return df

df = load_data()

st.title("📊 Online Retail Analytics Dashboard")
st.markdown("Cloud-based pipeline: S3 → Lambda → RDS → Dashboard")

# --- Headline stats ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"£{df['Revenue'].sum():,.0f}")
col2.metric("Total Orders", f"{df['InvoiceNo'].nunique():,}")
col3.metric("Unique Customers", f"{df['CustomerID'].nunique():,}")
col4.metric("Avg Order Value", f"£{df.groupby('InvoiceNo')['Revenue'].sum().mean():,.2f}")

st.divider()

# --- Monthly revenue trend ---
st.subheader("Monthly Revenue Trend")
monthly = df.groupby(['Year', 'Month'])['Revenue'].sum().reset_index()
monthly['period'] = monthly['Year'].astype(str) + '-' + monthly['Month'].astype(str).str.zfill(2)
monthly = monthly.sort_values('period')
fig1 = px.line(monthly, x='period', y='Revenue', markers=True)
st.plotly_chart(fig1, use_container_width=True)

# --- Two columns: countries + products ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 Countries by Revenue")
    top_countries = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(10).reset_index()
    fig2 = px.bar(top_countries, x='Revenue', y='Country', orientation='h')
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("Top 10 Products by Quantity Sold")
    top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10).reset_index()
    fig3 = px.bar(top_products, x='Quantity', y='Description', orientation='h')
    st.plotly_chart(fig3, use_container_width=True)

# --- Revenue by day of week ---
st.subheader("Revenue by Day of Week")
dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
dow_revenue = df.groupby('DayOfWeek')['Revenue'].sum().reindex(dow_order).reset_index()
fig4 = px.bar(dow_revenue, x='DayOfWeek', y='Revenue')
st.plotly_chart(fig4, use_container_width=True)