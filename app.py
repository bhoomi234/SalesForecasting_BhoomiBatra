import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(
    page_title="Retail Sales Forecast Dashboard",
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

st.title("📊 Retail Sales Forecasting Dashboard")
st.caption("Business Intelligence Dashboard for Sales Forecasting, Anomaly Detection and Product Segmentation")


# Sidebar

page = st.sidebar.selectbox(
    "Select Dashboard",
    [
        "Sales Overview",
        "Anomaly Report",
        "Product Demand Segments",
        "Business Insights"
    ]
)


if page == "Sales Overview":

    st.header("📈 Sales Overview")

    total_sales = monthly_sales["Sales"].sum()
    avg_sales = monthly_sales["Sales"].mean()
    max_sales = monthly_sales["Sales"].max()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Sales",
        f"₹ {total_sales:,.0f}"
    )

    col2.metric(
        "Average Monthly Sales",
        f"₹ {avg_sales:,.0f}"
    )

    col3.metric(
        "Highest Sales",
        f"₹ {max_sales:,.0f}"
    )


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


elif page == "Anomaly Report":

    st.header("🚨 Sales Anomaly Detection")


    anomalies = anomaly_data[
        anomaly_data["Anomaly"] == -1
    ]


    col1, col2 = st.columns(2)

    col1.metric(
        "Total Anomalies",
        len(anomalies)
    )

    col2.metric(
        "Normal Records",
        len(anomaly_data)-len(anomalies)
    )


    st.subheader("Detected Unusual Sales")

    st.dataframe(
        anomalies.style.format(
            {"Sales":"₹ {:,.2f}"}
        )
    )


    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(
        anomaly_data["Order Date"],
        anomaly_data["Sales"]
    )

    ax.scatter(
        anomalies["Order Date"],
        anomalies["Sales"]
    )

    ax.set_title("Sales Anomalies")
    ax.grid(True)

    st.pyplot(fig)



elif page == "Product Demand Segments":

    st.header("📦 Product Demand Segmentation")


    cluster_data = cluster_data.copy()


    if "Cluster" in cluster_data.columns:

        cluster_data["Segment"] = cluster_data["Cluster"].map(
            {
                0:"Stable Demand Products",
                1:"High Value Products",
                2:"Fast Growing Products"
            }
        )


    st.subheader("Product Segments")


    st.dataframe(
        cluster_data.style.format(
            {
                "Total_Sales":"₹ {:,.0f}",
                "Avg_Order_Value":"₹ {:,.0f}",
                "Sales_Volatility":"₹ {:,.0f}",
                "Growth_Rate":"{:.2%}"
            }
        )
    )


    st.subheader("Recommended Stock Strategy")


    strategy = pd.DataFrame(
        {
            "Segment":
            [
                "High Value Products",
                "Fast Growing Products",
                "Stable Demand Products"
            ],

            "Strategy":
            [
                "Maintain safety stock and frequent monitoring",
                "Increase inventory gradually based on demand",
                "Use regular replenishment planning"
            ]
        }
    )


    st.table(strategy)






elif page == "Business Insights":

    st.header("💡 Business Recommendations")


    st.success(
        """
        1. Increase inventory before peak season as sales show upward trend.

        2. Focus supply chain planning on high-value products.

        3. Monitor unusual sales events to improve forecasting accuracy.
        """
    )


    st.warning(
        """
        Risk:
        Forecast accuracy can decrease during unexpected events
        such as market changes, promotions or supply disruptions.
        """
    )

