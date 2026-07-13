
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# Page Configuration
st.set_page_config(
    page_title="Sales Forecast Dashboard",
    layout="wide"
)


# Load Data

monthly_sales = pd.read_csv(
    "monthly_sales.csv",
    parse_dates=["Order Date"]
)

anomaly_data = pd.read_csv(
    "anomaly_results.csv",
    parse_dates=["Order Date"]
)

cluster_data = pd.read_csv(
    "cluster_results.csv"
)


# Title

st.title("📊 Sales Forecasting Dashboard")


# Sidebar Menu

page = st.sidebar.selectbox(
    "Select Page",
    [
        "Sales Overview",
        "Anomaly Report",
        "Product Demand Segments"
    ]
)


# Page 1: Sales Overview

if page == "Sales Overview":

    st.header("Sales Overview Dashboard")

    st.subheader("Monthly Sales Trend")

    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(
        monthly_sales["Order Date"],
        monthly_sales["Sales"],
        marker="o"
    )

    ax.set_xlabel("Date")
    ax.set_ylabel("Sales")

    ax.grid(True)

    st.pyplot(fig)



# Page 2: Anomaly Report

elif page == "Anomaly Report":

    st.header("Sales Anomaly Detection")

    anomalies = anomaly_data[
        anomaly_data["Anomaly"] == -1
    ]

    st.write(
        "Detected Anomalies:",
        len(anomalies)
    )

    st.dataframe(anomalies)


    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(
        anomaly_data["Order Date"],
        anomaly_data["Sales"]
    )

    ax.scatter(
        anomalies["Order Date"],
        anomalies["Sales"]
    )

    ax.set_title(
        "Sales Anomalies"
    )

    ax.grid(True)

    st.pyplot(fig)



# Page 3: Product Segmentation

elif page == "Product Demand Segments":

    st.header(
        "Product Demand Segmentation"
    )

    st.dataframe(
        cluster_data
    )
