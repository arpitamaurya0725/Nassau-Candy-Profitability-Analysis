
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Nassau Candy | Profitability Dashboard",
    page_icon="🍬",
    layout="wide"
)

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    file_path = (
        Path(__file__).resolve().parent.parent
        / "data" / "processed" / "dashboard_data.csv"
    )

    data = pd.read_csv(file_path)

    data["Order Date"] = pd.to_datetime(data["Order Date"])

    data["Gross Margin (%)"] = (
        data["Gross Profit"] / data["Sales"] * 100
    )

    data["Profit per Unit"] = (
        data["Gross Profit"] / data["Units"]
    )

    return data


df = load_data()

# ---------------- DASHBOARD TITLE ----------------

st.title("🍬 Nassau Candy Distributor")
st.subheader("Product Line Profitability & Margin Performance")
st.caption("Interactive Business Intelligence Dashboard")

st.divider()

# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.header("Dashboard Filters")

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

division_options = ["All"] + sorted(
    df["Division"].unique().tolist()
)

selected_division = st.sidebar.selectbox(
    "Select Division",
    division_options
)

margin_threshold = st.sidebar.slider(
    "Minimum Gross Margin (%)",
    min_value=0,
    max_value=100,
    value=0
)

product_search = st.sidebar.text_input(
    "Search Product",
    placeholder="Enter product name..."
)

# ---------------- APPLY FILTERS ----------------

filtered_df = df.copy()

if len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df["Order Date"].dt.date >= start_date)
        & (filtered_df["Order Date"].dt.date <= end_date)
    ]

if selected_division != "All":
    filtered_df = filtered_df[
        filtered_df["Division"] == selected_division
    ]

filtered_df = filtered_df[
    filtered_df["Gross Margin (%)"] >= margin_threshold
]

if product_search:
    filtered_df = filtered_df[
        filtered_df["Product Name"].str.contains(
            product_search,
            case=False,
            na=False
        )
    ]

# ---------------- KPI CALCULATIONS ----------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Gross Profit"].sum()
total_cost = filtered_df["Cost"].sum()
total_units = filtered_df["Units"].sum()
total_orders = filtered_df["Order ID"].nunique()

overall_margin = (
    total_profit / total_sales * 100
    if total_sales > 0 else 0
)

# ---------------- KPI CARDS ----------------

st.header("Business Performance Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"{total_sales:,.2f}")
col2.metric("Gross Profit", f"{total_profit:,.2f}")
col3.metric("Total Cost", f"{total_cost:,.2f}")
col4.metric("Gross Margin", f"{overall_margin:.2f}%")
col5.metric("Total Orders", f"{total_orders:,}")

st.divider()

if filtered_df.empty:
    st.warning("No records match the selected filters.")

else:

    # ---------------- SALES AND PROFIT TREND ----------------

    st.header("Sales & Profitability Trends")

    monthly_data = (
        filtered_df
        .set_index("Order Date")
        .resample("MS")
        .agg({
            "Sales": "sum",
            "Gross Profit": "sum"
        })
        .reset_index()
    )

    monthly_chart = px.line(
        monthly_data,
        x="Order Date",
        y=["Sales", "Gross Profit"],
        markers=True,
        title="Monthly Sales vs Gross Profit"
    )

    st.plotly_chart(
        monthly_chart,
        use_container_width=True
    )

    # ---------------- DIVISION ANALYSIS ----------------

    st.header("Division-wise Performance")

    division_data = (
        filtered_df.groupby("Division")
        .agg(
            Sales=("Sales", "sum"),
            Gross_Profit=("Gross Profit", "sum")
        )
        .reset_index()
    )

    col1, col2 = st.columns(2)

    with col1:
        fig_division = px.bar(
            division_data,
            x="Division",
            y="Sales",
            title="Sales by Division",
            text_auto=".2s"
        )

        st.plotly_chart(
            fig_division,
            use_container_width=True
        )

    with col2:
        fig_profit = px.pie(
            division_data,
            names="Division",
            values="Gross_Profit",
            title="Gross Profit Contribution by Division"
        )

        st.plotly_chart(
            fig_profit,
            use_container_width=True
        )

    # ---------------- PRODUCT PROFITABILITY ----------------

    st.header("Product-wise Profitability")

    product_data = (
        filtered_df.groupby("Product Name")
        .agg(
            Sales=("Sales", "sum"),
            Gross_Profit=("Gross Profit", "sum"),
            Units=("Units", "sum")
        )
        .reset_index()
    )

    product_data["Gross Margin (%)"] = (
        product_data["Gross_Profit"]
        / product_data["Sales"] * 100
    )

    product_data = product_data.sort_values(
        "Gross_Profit",
        ascending=False
    )

    product_chart = px.bar(
        product_data,
        x="Product Name",
        y="Gross_Profit",
        color="Gross Margin (%)",
        title="Product-wise Gross Profit",
        hover_data=["Sales", "Gross Margin (%)"]
    )

    product_chart.update_layout(
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        product_chart,
        use_container_width=True
    )

    # ---------------- REGIONAL ANALYSIS ----------------

    st.header("Regional Performance")

    region_data = (
        filtered_df.groupby("Region")
        .agg(
            Sales=("Sales", "sum"),
            Gross_Profit=("Gross Profit", "sum")
        )
        .reset_index()
    )

    region_chart = px.bar(
        region_data,
        x="Region",
        y=["Sales", "Gross_Profit"],
        barmode="group",
        title="Region-wise Sales and Gross Profit"
    )

    st.plotly_chart(
        region_chart,
        use_container_width=True
    )

    # ---------------- SHIPPING ANALYSIS ----------------

    st.header("Shipping Mode Analysis")

    shipping_data = (
        filtered_df.groupby("Ship Mode")
        .agg(
            Sales=("Sales", "sum"),
            Gross_Profit=("Gross Profit", "sum")
        )
        .reset_index()
    )

    shipping_chart = px.bar(
        shipping_data,
        x="Ship Mode",
        y=["Sales", "Gross_Profit"],
        barmode="group",
        title="Shipping Mode-wise Performance"
    )

    st.plotly_chart(
        shipping_chart,
        use_container_width=True
    )

    # ---------------- DETAILED DATA TABLE ----------------

    st.header("Detailed Product Performance")

    st.dataframe(
        product_data.round(2),
        use_container_width=True,
        hide_index=True
    )

    # ---------------- DATA SUMMARY ----------------

    st.divider()

    st.caption(
        f"Showing {len(filtered_df):,} records out of "
        f"{len(df):,} original records."
    )

    st.caption(
        "Note: Gross Profit and Gross Margin are calculated "
        "using the supplied dataset. Currency was not specified "
        "in the source data."
    )

st.divider()

st.caption(
    "Nassau Candy Distributor | Product Line Profitability Analysis"
)
