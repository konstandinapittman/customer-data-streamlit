import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page setup
st.set_page_config(
    page_title="Customer Data Analysis",
    page_icon="📊",
    layout="wide"
)

# Load the dataset
df = pd.read_csv("customers.csv")

# Title
st.title("Customer Data Analysis")
st.write("An exploratory analysis of customer information and credit limits.")

# Dataset overview
st.header("Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Number of Customers", len(df))

with col2:
    st.metric("Number of Columns", len(df.columns))

with col3:
    st.metric("Average Credit Limit", f"${df['creditLimit'].mean():,.2f}")

# Show the data
st.subheader("Customer Data")
st.dataframe(df)

# Basic statistics
st.header("Initial Exploratory Data Analysis")

st.subheader("Summary Statistics")
st.dataframe(df.describe())

# Missing values
st.subheader("Missing Values")
missing_values = df.isnull().sum()
st.dataframe(missing_values.rename("Missing Values"))

# Customers by country
st.subheader("Customers by Country")

country_counts = df["country"].value_counts()

fig, ax = plt.subplots(figsize=(10, 5))
country_counts.plot(kind="bar", ax=ax)

ax.set_title("Number of Customers by Country")
ax.set_xlabel("Country")
ax.set_ylabel("Number of Customers")
plt.xticks(rotation=45, ha="right")

st.pyplot(fig)

# Credit limit distribution
st.subheader("Credit Limit Distribution")

fig, ax = plt.subplots(figsize=(10, 5))
sns.histplot(df["creditLimit"], bins=15, kde=True, ax=ax)

ax.set_title("Distribution of Customer Credit Limits")
ax.set_xlabel("Credit Limit ($)")
ax.set_ylabel("Number of Customers")

st.pyplot(fig)