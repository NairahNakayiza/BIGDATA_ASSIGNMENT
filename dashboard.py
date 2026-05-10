import streamlit as st
import pandas as pd

# -----------------------
# PAGE SETUP
# -----------------------
st.set_page_config(page_title="Patent Dashboard", layout="wide")
st.title("🌍 Global Patent Intelligence Dashboard")

# -----------------------
# LOAD CSV FILES
# -----------------------
top_inventors = pd.read_csv("top_inventors.csv")
top_companies = pd.read_csv("top_companies.csv")
trends = pd.read_csv("patent_trends.csv")
countries = pd.read_csv("country_trends.csv")

# -----------------------
# METRIC
# -----------------------
st.metric("Total Patents", int(trends["patents"].sum()))

# -----------------------
# TABLES
# -----------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top Inventors")
    st.dataframe(top_inventors)

with col2:
    st.subheader("🏢 Top Companies")
    st.dataframe(top_companies)

# -----------------------
# GRAPHS
# -----------------------
st.subheader("📈 Patent Trends Over Time")
st.line_chart(trends.set_index("year"))

st.subheader("🌍 Top Countries")
st.bar_chart(countries.set_index("country"))