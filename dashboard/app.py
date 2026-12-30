
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Nassau Candy | Profitability Intelligence",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. PREMIUM DASHBOARD THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #101426, #171D35 55%, #20243D);
    color: #F4F5FC;
}

[data-testid="stSidebar"] {
    background: #11172B;
    border-right: 1px solid #514B42;
}

.block-container {
    max-width: 1550px;
    padding-top: 1.8rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #F7F4EC !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #D4DAEC;
}

.hero {
    background: linear-gradient(115deg, #252D49, #38334B 65%, #514538);
    border: 1px solid #A58A5B;
    border-radius: 22px;
    padding: 32px 36px;
    margin-bottom: 26px;
    box-shadow: 0 12px 35px rgba(0,0,0,.25);
}

.hero-tag {
    color: #E2C58D;
    font-size: 12px;
    letter-spacing: 2.5px;
    font-weight: 800;
}

.hero-title {
    color: #FFFDF7;
    font-size: 34px;
    font-weight: 800;
    margin-top: 12px;
}

.hero-subtitle {
    color: #D2D4E2;
    font-size: 15px;
    margin-top: 10px;
    line-height: 1.8;
}

.section-heading {
    color: #F0D9A8;
    font-size: 22px;
    font-weight: 700;
    margin-top: 22px;
    margin-bottom: 5px;
}

.section-caption {
    color: #AAB4CD;
    font-size: 13px;
    margin-bottom: 18px;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #252F4D, #202840);
    border: 1px solid #77664F;
    padding: 20px 18px;
    border-radius: 17px;
    min-height: 112px;
    box-shadow: 0 7px 22px rgba(0,0,0,.17);
}

div[data-testid="stMetricLabel"] {
    color: #D7C49E !important;
    font-size: 13px;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #FFFDF7 !important;
    font-size: 25px;
    font-weight: 800;
}

div[data-testid="stPlotlyChart"] {
    background: #1D2742;
    border: 1px solid #514D49;
    border-radius: 16px;
    padding: 10px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #514D49;
    border-radius: 13px;
}

.info-card {
    background: linear-gradient(120deg, #202D4C, #292C43);
    border: 1px solid #777052;
    border-radius: 15px;
    padding: 21px 24px;
    margin: 12px 0;
    color: #E4E5EF;
    line-height: 1.9;
}

.warning-card {
    background: #352D27;
    border: 1px solid #B28C59;
    border-radius: 15px;
    padding: 21px 24px;
    margin: 12px 0;
    color: #F5DFC1;
    line-height: 1.9;
}

.insight-card {
    background: linear-gradient(120deg, #292D48, #343149);
    border: 1px solid #8C7958;
    border-radius: 15px;
    padding: 17px 19px;
    min-height: 125px;
    margin-bottom: 12px;
    color: #E7E6F0;
    line-height: 1.7;
}

.insight-title {
    color: #E7C98F;
    font-size: 13px;
    font-weight: 800;
    margin-bottom: 7px;
}

.insight-value {
    color: #FFFDF7;
    font-size: 20px;
    font-weight: 800;
}

.stButton > button, .stDownloadButton > button {
    background: linear-gradient(100deg, #A88A57, #D0AF76);
    color: #171A27;
    border: none;
    border-radius: 10px;
    font-weight: 700;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    background: #E0C18B;
    color: #171A27;
}

hr {
    border-color: #514D49;
}

footer, #MainMenu {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. LOAD AND PREPARE DATA
# =========================================================

@st.cache_data
def load_data():

    file_path = (
        Path(__file__).resolve().parent.parent
        / "data" / "processed" / "dashboard_data.csv"
    )

    data = pd.read_csv(file_path)

    required_columns = [
        "Order Date", "Ship Date", "Sales", "Gross Profit",
        "Cost", "Units", "Order ID", "Division",
        "Product Name", "Region", "Ship Mode",
        "Customer ID", "Country/Region"
    ]

    missing_columns = [
        col for col in required_columns if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    data["Order Date"] = pd.to_datetime(
        data["Order Date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    data["Ship Date"] = pd.to_datetime(
        data["Ship Date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    for col in ["Sales", "Gross Profit", "Cost", "Units"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    data["Gross Margin (%)"] = (
        data["Gross Profit"] / data["Sales"] * 100
    )

    data["Profit per Unit"] = (
        data["Gross Profit"] / data["Units"]
    )

    data["Shipping Days"] = (
        data["Ship Date"] - data["Order Date"]
    ).dt.days

    return data


try:
    df = load_data()

except Exception as error:
    st.error(f"Dashboard data could not be loaded: {error}")
    st.stop()


if df["Order Date"].isna().all():
    st.error("Order dates could not be read. Check dashboard_data.csv.")
    st.stop()

df = df.dropna(subset=["Order Date"]).copy()


# =========================================================
# 4. SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown("## 🍬 Nassau Candy")
st.sidebar.caption("PROFITABILITY INTELLIGENCE")
st.sidebar.divider()

st.sidebar.markdown("### Dashboard Filters")

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

division_options = ["All"] + sorted(
    df["Division"].dropna().unique().tolist()
)

selected_division = st.sidebar.selectbox(
    "Select Division",
    division_options
)

margin_threshold = st.sidebar.slider(
    "Minimum Gross Margin (%)",
    min_value=0,
    max_value=100,
    value=0,
    step=1
)

product_search = st.sidebar.text_input(
    "Search Product",
    placeholder="Search product name..."
)

st.sidebar.divider()
st.sidebar.markdown("### Dataset Information")

st.sidebar.caption(f"Total Records: {len(df):,}")
st.sidebar.caption(f"Products: {df['Product Name'].nunique()}")
st.sidebar.caption(f"Customers: {df['Customer ID'].nunique()}")
st.sidebar.caption(f"Countries: {df['Country/Region'].nunique()}")

st.sidebar.divider()
st.sidebar.caption("Nassau Candy Distributor")
st.sidebar.caption("Business Analytics | 2024–2025")


# =========================================================
# 5. APPLY FILTERS
# =========================================================

filtered_df = df.copy()

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

    start_date, end_date = date_range

    if start_date and end_date:
        filtered_df = filtered_df[
            (filtered_df["Order Date"].dt.date >= start_date)
            & (filtered_df["Order Date"].dt.date <= end_date)
        ]

elif date_range:
    filtered_df = filtered_df[
        filtered_df["Order Date"].dt.date == date_range
    ]

if selected_division != "All":
    filtered_df = filtered_df[
        filtered_df["Division"] == selected_division
    ]

# This slider filters individual transaction rows before aggregation.
# Consequently, all downstream KPIs and charts reflect only qualifying rows.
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

if filtered_df.empty:
    st.warning(
        "No records match the selected filters. Please adjust your filters."
    )
    st.stop()


# =========================================================
# 6. CHART THEME HELPER
# =========================================================

def style_chart(fig, height=390):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#1D2742",
        plot_bgcolor="#1D2742",
        font=dict(
            family="DM Sans",
            color="#E0E3EF",
            size=12
        ),
        title_font=dict(
            size=17,
            color="#E9D3A6"
        ),
        height=height,
        margin=dict(l=35, r=25, t=65, b=45),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#D5D9E8")
        ),
        hoverlabel=dict(
            bgcolor="#343149",
            font_color="white"
        )
    )

    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(gridcolor="#38445F", zeroline=False)

    return fig


def section_heading(title, caption):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="section-caption">{caption}</div>',
        unsafe_allow_html=True
    )


# =========================================================
# 7. DASHBOARD HEADER
# =========================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">BUSINESS INTELLIGENCE • 2024–2025</div>
    <div class="hero-title">🍬 Nassau Candy Distributor</div>
    <div class="hero-subtitle">
        Product Line Profitability & Margin Performance
        <br>
        An interactive view of sales, profitability,
        products, customers and business performance.
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 8. KPI OVERVIEW
# =========================================================

section_heading(
    "Business Performance Overview",
    "Financial and operational indicators based on selected filters."
)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Gross Profit"].sum()
total_cost = filtered_df["Cost"].sum()
total_units = filtered_df["Units"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_records = len(filtered_df)

overall_margin = (
    total_profit / total_sales * 100 if total_sales else 0
)

# Margin volatility is calculated from monthly weighted gross margins.
monthly_margin_kpi = (
    filtered_df.set_index("Order Date")
    .resample("MS")
    .agg({"Sales": "sum", "Gross Profit": "sum"})
)
monthly_margin_kpi = monthly_margin_kpi[
    monthly_margin_kpi["Sales"] > 0
].copy()
monthly_margin_kpi["Monthly Weighted Margin (%)"] = (
    monthly_margin_kpi["Gross Profit"] / monthly_margin_kpi["Sales"] * 100
)
margin_volatility = (
    monthly_margin_kpi["Monthly Weighted Margin (%)"].std(ddof=1)
    if len(monthly_margin_kpi) >= 2 else None
)

k1, k2, k3, k4 = st.columns(4)
k5, k6, k7 = st.columns(3)

k1.metric("💰 Total Sales", f"{total_sales:,.2f}")
k2.metric("📈 Gross Profit", f"{total_profit:,.2f}")
k3.metric("📦 Total Cost", f"{total_cost:,.2f}")
k4.metric("🎯 Gross Margin", f"{overall_margin:.2f}%")

k5.metric("🛒 Total Orders", f"{total_orders:,}")
k6.metric("📊 Total Units", f"{total_units:,.0f}")
k7.metric(
    "📉 Monthly Margin Volatility",
    f"{margin_volatility:.2f} pp" if margin_volatility is not None else "N/A",
    help="Sample standard deviation of monthly weighted gross margin, expressed in percentage points. Requires at least two months."
)

st.caption(
    f"Showing {total_records:,} records out of {len(df):,} available records."
)

st.divider()


# =========================================================
# 9. EXECUTIVE INSIGHTS
# =========================================================

section_heading(
    "✦ Executive Insights",
    "Key observations generated from the currently selected data."
)

division_insights = (
    filtered_df.groupby("Division")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

product_insights = (
    filtered_df.groupby("Product Name")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

region_insights = (
    filtered_df.groupby("Region")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

best_division = division_insights.loc[
    division_insights["Profit"].idxmax()
]

top_revenue_division = division_insights.loc[
    division_insights["Sales"].idxmax()
]

best_product = product_insights.loc[
    product_insights["Profit"].idxmax()
]

best_region = region_insights.loc[
    region_insights["Profit"].idxmax()
]

revenue_share = (
    top_revenue_division["Sales"] / total_sales * 100
    if total_sales else 0
)

insight_cols = st.columns(4)

with insight_cols[0]:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">TOP PROFIT DIVISION</div>
        <div class="insight-value">{best_division['Division']}</div>
        <div>Gross Profit: {best_division['Profit']:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with insight_cols[1]:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">TOP PROFIT PRODUCT</div>
        <div class="insight-value">{best_product['Product Name']}</div>
        <div>Gross Profit: {best_product['Profit']:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with insight_cols[2]:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">LEADING REGION</div>
        <div class="insight-value">{best_region['Region']}</div>
        <div>Gross Profit: {best_region['Profit']:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with insight_cols[3]:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-title">TOP REVENUE DIVISION SHARE</div>
        <div class="insight-value">{revenue_share:.2f}%</div>
        <div>{top_revenue_division['Division']} revenue share</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()


# =========================================================
# 10. SALES AND PROFITABILITY TRENDS
# =========================================================

section_heading(
    "📈 Sales & Profitability Trends",
    "Monthly movement in revenue and gross profit."
)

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
    color_discrete_sequence=["#D5B477", "#B9A4F4"],
    labels={
        "Order Date": "Month",
        "value": "Amount",
        "variable": "Metric"
    }
)

monthly_chart.update_traces(
    line=dict(width=3),
    marker=dict(size=7)
)

monthly_chart.update_layout(hovermode="x unified")

st.plotly_chart(
    style_chart(monthly_chart, 420),
    use_container_width=True
)

st.divider()


# =========================================================
# 11. DIVISION ANALYSIS
# =========================================================

section_heading(
    "🍫 Division-wise Performance",
    "Compare revenue, gross profit and profitability across divisions."
)

division_data = (
    filtered_df.groupby("Division")
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Cost=("Cost", "sum"),
        Units=("Units", "sum")
    )
    .reset_index()
)

division_data["Gross Margin (%)"] = (
    division_data["Gross_Profit"] / division_data["Sales"] * 100
)

c1, c2 = st.columns(2)

with c1:
    division_chart = px.bar(
        division_data,
        x="Division",
        y="Sales",
        color="Division",
        text_auto=".2s",
        color_discrete_sequence=[
            "#D5B477", "#B9A4F4", "#75C6C0"
        ]
    )
    division_chart.update_layout(showlegend=False)

    st.plotly_chart(
        style_chart(division_chart),
        use_container_width=True
    )

with c2:
    division_pie = px.pie(
        division_data,
        names="Division",
        values="Gross_Profit",
        hole=0.62,
        color_discrete_sequence=[
            "#D5B477", "#B9A4F4", "#75C6C0"
        ]
    )

    division_pie.update_traces(
        textinfo="percent+label",
        textfont_size=12
    )

    st.plotly_chart(
        style_chart(division_pie),
        use_container_width=True
    )

st.dataframe(
    division_data.round(2),
    use_container_width=True,
    hide_index=True
)

st.divider()


# =========================================================
# 12. PRODUCT PROFITABILITY
# =========================================================

section_heading(
    "🏆 Product-wise Profitability",
    "Identify products contributing most to gross profit."
)

product_data = (
    filtered_df.groupby(["Product Name", "Division"])
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Cost=("Cost", "sum"),
        Units=("Units", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
)

product_data["Gross Margin (%)"] = (
    product_data["Gross_Profit"] / product_data["Sales"] * 100
)

product_data["Profit per Unit"] = (
    product_data["Gross_Profit"] / product_data["Units"]
)

product_data["Revenue Contribution (%)"] = (
    product_data["Sales"] / total_sales * 100
)

product_data["Profit Contribution (%)"] = (
    product_data["Gross_Profit"] / total_profit * 100
)

product_data = product_data.sort_values(
    "Gross_Profit",
    ascending=True
)

product_chart = px.bar(
    product_data,
    x="Gross_Profit",
    y="Product Name",
    orientation="h",
    color="Gross Margin (%)",
    color_continuous_scale=[
        "#806CA9", "#B9A4F4", "#D5B477"
    ],
    hover_data=[
        "Sales", "Gross Margin (%)", "Units",
        "Profit per Unit"
    ],
    labels={
        "Gross_Profit": "Gross Profit",
        "Product Name": "Product"
    }
)

product_chart.update_layout(
    coloraxis_colorbar_title="Margin (%)"
)

st.plotly_chart(
    style_chart(product_chart, 570),
    use_container_width=True
)

st.divider()


# =========================================================
# 13. COST VS SALES SCATTER ANALYSIS
# =========================================================

section_heading(
    "💹 Cost Structure Diagnostics",
    "Examine the relationship between sales, cost and gross profit."
)

scatter_data = filtered_df.copy()

scatter_chart = px.scatter(
    scatter_data,
    x="Sales",
    y="Cost",
    color="Division",
    size="Gross Profit",
    hover_name="Product Name",
    hover_data=["Gross Margin (%)", "Units"],
    color_discrete_sequence=[
        "#D5B477", "#B9A4F4", "#75C6C0"
    ],
    labels={
        "Sales": "Sales",
        "Cost": "Cost",
        "Gross Profit": "Gross Profit"
    }
)

st.plotly_chart(
    style_chart(scatter_chart, 470),
    use_container_width=True
)

st.caption(
    "Each point represents a dataset record. Larger points indicate higher gross profit."
)

st.divider()


# =========================================================
# 14. MARGIN DISTRIBUTION BY DIVISION
# =========================================================

section_heading(
    "📊 Gross Margin Distribution",
    "Compare the spread and variation of transaction-level gross margins."
)

margin_chart = px.box(
    filtered_df,
    x="Division",
    y="Gross Margin (%)",
    color="Division",
    points="outliers",
    color_discrete_sequence=[
        "#D5B477", "#B9A4F4", "#75C6C0"
    ]
)

st.plotly_chart(
    style_chart(margin_chart, 450),
    use_container_width=True
)

st.caption(
    "Box plots show the median, spread and potential outliers in transaction-level margins."
)

st.divider()


# =========================================================
# 15. MARGIN RISK FLAGS
# =========================================================

section_heading(
    "🚩 Product Margin Risk Flags",
    "Identify products that may need closer pricing or cost review."
)

risk_data = (
    filtered_df.groupby(["Product Name", "Division"])
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Cost=("Cost", "sum"),
        Units=("Units", "sum")
    )
    .reset_index()
)

risk_data["Gross Margin (%)"] = (
    risk_data["Gross_Profit"] / risk_data["Sales"] * 100
)

risk_data["Cost-to-Sales (%)"] = (
    risk_data["Cost"] / risk_data["Sales"] * 100
)

def assign_risk(margin):
    if margin < 50:
        return "High Review Priority"
    elif margin < 60:
        return "Moderate Review Priority"
    else:
        return "No Low-Margin Flag"

risk_data["Margin Review Flag"] = (
    risk_data["Gross Margin (%)"].apply(assign_risk)
)

risk_data = risk_data.sort_values("Gross Margin (%)")

st.dataframe(
    risk_data[
        [
            "Product Name", "Division", "Sales",
            "Gross_Profit", "Gross Margin (%)",
            "Cost-to-Sales (%)", "Margin Review Flag"
        ]
    ].round(2),
    use_container_width=True,
    hide_index=True
)

high_risk_count = (
    risk_data["Margin Review Flag"] == "High Review Priority"
).sum()

moderate_risk_count = (
    risk_data["Margin Review Flag"] == "Moderate Review Priority"
).sum()

r1, r2, r3 = st.columns(3)

r1.metric("High Review Priority", int(high_risk_count))
r2.metric("Moderate Review Priority", int(moderate_risk_count))
r3.metric("Products Analysed", len(risk_data))

st.caption(
    "Review thresholds used here: below 50% = high priority; "
    "50% to below 60% = moderate priority. These are analytical "
    "screening thresholds, not company-approved targets."
)

st.divider()


# =========================================================
# 16. PARETO REVENUE AND PROFIT ANALYSIS
# =========================================================

section_heading(
    "📌 Product Concentration | Pareto Analysis",
    "Measure how much revenue and gross profit are concentrated in leading products."
)

pareto_data = (
    filtered_df.groupby("Product Name")
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

pareto_revenue = pareto_data.sort_values(
    "Sales", ascending=False
).copy()

pareto_profit = pareto_data.sort_values(
    "Gross_Profit", ascending=False
).copy()

pareto_revenue["Revenue Contribution (%)"] = (
    pareto_revenue["Sales"] / pareto_revenue["Sales"].sum() * 100
)

pareto_revenue["Cumulative Contribution (%)"] = (
    pareto_revenue["Revenue Contribution (%)"].cumsum()
)

pareto_profit["Profit Contribution (%)"] = (
    pareto_profit["Gross_Profit"] / pareto_profit["Gross_Profit"].sum() * 100
)

pareto_profit["Cumulative Contribution (%)"] = (
    pareto_profit["Profit Contribution (%)"].cumsum()
)

p1, p2 = st.columns(2)

with p1:
    revenue_pareto_chart = px.bar(
        pareto_revenue,
        x="Product Name",
        y="Cumulative Contribution (%)",
        title="Cumulative Revenue Contribution",
        color_discrete_sequence=["#D5B477"]
    )

    revenue_pareto_chart.add_hline(
        y=80,
        line_dash="dash",
        line_color="#B9A4F4",
        annotation_text="80% Reference"
    )

    revenue_pareto_chart.update_xaxes(tickangle=-45)

    st.plotly_chart(
        style_chart(revenue_pareto_chart, 430),
        use_container_width=True
    )

with p2:
    profit_pareto_chart = px.bar(
        pareto_profit,
        x="Product Name",
        y="Cumulative Contribution (%)",
        title="Cumulative Profit Contribution",
        color_discrete_sequence=["#75C6C0"]
    )

    profit_pareto_chart.add_hline(
        y=80,
        line_dash="dash",
        line_color="#B9A4F4",
        annotation_text="80% Reference"
    )

    profit_pareto_chart.update_xaxes(tickangle=-45)

    st.plotly_chart(
        style_chart(profit_pareto_chart, 430),
        use_container_width=True
    )

top_five_revenue_share = (
    pareto_revenue.head(5)["Sales"].sum()
    / pareto_revenue["Sales"].sum() * 100
)

top_five_profit_share = (
    pareto_profit.head(5)["Gross_Profit"].sum()
    / pareto_profit["Gross_Profit"].sum() * 100
)

pa1, pa2 = st.columns(2)

pa1.metric(
    "Top 5 Products - Revenue Share",
    f"{top_five_revenue_share:.2f}%"
)

pa2.metric(
    "Top 5 Products - Profit Share",
    f"{top_five_profit_share:.2f}%"
)

st.caption(
    "The 80% line is a reference threshold. The actual cumulative "
    "contribution indicates whether the classic 80/20 pattern is present."
)

st.divider()


# =========================================================
# 17. PRODUCT DEPENDENCY INDICATORS
# =========================================================

section_heading(
    "🔎 Product Dependency Indicators",
    "Evaluate the business contribution represented by the leading products."
)

top_product_profit_share = (
    pareto_profit.iloc[0]["Gross_Profit"]
    / pareto_profit["Gross_Profit"].sum() * 100
)

top_three_profit_share = (
    pareto_profit.head(3)["Gross_Profit"].sum()
    / pareto_profit["Gross_Profit"].sum() * 100
)

top_five_profit_share = (
    pareto_profit.head(5)["Gross_Profit"].sum()
    / pareto_profit["Gross_Profit"].sum() * 100
)

d1, d2, d3 = st.columns(3)

d1.metric(
    "Top Product Profit Share",
    f"{top_product_profit_share:.2f}%"
)

d2.metric(
    "Top 3 Products Profit Share",
    f"{top_three_profit_share:.2f}%"
)

d3.metric(
    "Top 5 Products Profit Share",
    f"{top_five_profit_share:.2f}%"
)

st.dataframe(
    pareto_profit[
        [
            "Product Name", "Gross_Profit",
            "Profit Contribution (%)",
            "Cumulative Contribution (%)"
        ]
    ].round(2),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "These indicators measure gross-profit concentration. "
    "They do not establish supply-chain dependency or product substitutability."
)

st.divider()


# =========================================================
# 18. PRICING AND COST REVIEW INDICATORS
# =========================================================

section_heading(
    "🛠️ Pricing & Cost Review Indicators",
    "Screen products for possible repricing or cost negotiation review."
)

review_data = risk_data.copy()

def review_recommendation(row):

    if row["Gross Margin (%)"] < 50:
        return "Review pricing and manufacturing cost"

    elif row["Gross Margin (%)"] < 60:
        return "Monitor margin and review cost structure"

    else:
        return "No low-margin review flag"

review_data["Review Indicator"] = review_data.apply(
    review_recommendation,
    axis=1
)

st.dataframe(
    review_data[
        [
            "Product Name", "Sales", "Cost",
            "Gross_Profit", "Gross Margin (%)",
            "Cost-to-Sales (%)", "Review Indicator"
        ]
    ].round(2),
    use_container_width=True,
    hide_index=True
)

st.info(
    "These are screening indicators only. Actual repricing or cost "
    "negotiation decisions require additional information such as "
    "market prices, demand elasticity, supplier contracts and operating costs."
)

st.divider()



# =========================================================
# 19. FACTORY LOCATIONS AND PRODUCT-TO-FACTORY MAPPING
# =========================================================

section_heading(
    "🏭 Factory Locations & Product Mapping",
    "Factory coordinates and product associations supplied in the assignment brief. "
    "This is a location reference map, not a shipping-route or logistics-efficiency map."
)

factory_rows = [
    {
        "Factory": "Lot's O' Nuts",
        "Latitude": 32.881893,
        "Longitude": -111.768036,
        "Products": "Wonka Bar - Nutty Crunch Surprise; Wonka Bar - Fudge Mallows; "
                    "Wonka Bar - Scrumdiddlyumptious"
    },
    {
        "Factory": "Wicked Choccy's",
        "Latitude": 32.076176,
        "Longitude": -81.088371,
        "Products": "Wonka Bar - Milk Chocolate; Wonka Bar - Triple Dazzle Caramel"
    },
    {
        "Factory": "Sugar Shack",
        "Latitude": 48.119140,
        "Longitude": -96.181150,
        "Products": "Laffy Taffy; SweeTARTS; Nerds; Fun Dip; Fizzy Lifting Drinks"
    },
    {
        "Factory": "Secret Factory",
        "Latitude": 41.446333,
        "Longitude": -90.565487,
        "Products": "Everlasting Gobstopper; Lickable Wallpaper; Wonka Gum"
    },
    {
        "Factory": "The Other Factory",
        "Latitude": 35.117500,
        "Longitude": -89.971107,
        "Products": "Hair Toffee; Kazookles"
    }
]

factory_data = pd.DataFrame(factory_rows)

factory_map = px.scatter_geo(
    factory_data,
    lat="Latitude",
    lon="Longitude",
    hover_name="Factory",
    hover_data={
        "Products": True,
        "Latitude": ':.4f',
        "Longitude": ':.4f'
    },
    text="Factory",
    scope="north america",
    projection="albers usa",
    color="Factory",
    color_discrete_sequence=[
        "#D5B477", "#B9A4F4", "#75C6C0", "#E58F8F", "#8EB4E8"
    ],
    labels={
        "Latitude": "Latitude",
        "Longitude": "Longitude"
    }
)
factory_map.update_traces(
    marker=dict(size=13, line=dict(width=1, color="#FFFDF7")),
    textposition="top center"
)
factory_map.update_geos(
    showland=True,
    landcolor="#27334D",
    showocean=True,
    oceancolor="#17243D",
    showcountries=True,
    countrycolor="#64718B",
    showlakes=True,
    lakecolor="#17243D",
    bgcolor="#1D2742"
)

st.plotly_chart(
    style_chart(factory_map, 520),
    use_container_width=True
)

st.markdown("#### Product-to-Factory Reference")
st.dataframe(
    factory_data[["Factory", "Products", "Latitude", "Longitude"]],
    use_container_width=True,
    hide_index=True
)
st.caption(
    "Factory coordinates and product associations are reproduced from the assignment brief. "
    "They have not been independently geocoded or validated. The map does not show routes, "
    "distances, delivery times or factory-level production volumes."
)

st.divider()


# =========================================================
# 20. REGIONAL PERFORMANCE
# =========================================================

section_heading(
    "🌎 Regional Performance",
    "Revenue and gross profit across geographical regions."
)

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
    color_discrete_sequence=["#D5B477", "#B9A4F4"],
    labels={
        "value": "Amount",
        "variable": "Metric"
    }
)

st.plotly_chart(
    style_chart(region_chart),
    use_container_width=True
)

st.divider()


# =========================================================
# 21. SHIPPING MODE ANALYSIS
# =========================================================

section_heading(
    "🚚 Shipping Mode Analysis",
    "Compare sales and profitability by shipping method."
)

shipping_data = (
    filtered_df.groupby("Ship Mode")
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Total_Orders=("Order ID", "nunique"),
        Total_Records=("Order ID", "size")
    )
    .reset_index()
)

shipping_chart = px.bar(
    shipping_data,
    x="Ship Mode",
    y=["Sales", "Gross_Profit"],
    barmode="group",
    color_discrete_sequence=["#D5B477", "#B9A4F4"],
    labels={
        "value": "Amount",
        "variable": "Metric"
    }
)

st.plotly_chart(
    style_chart(shipping_chart),
    use_container_width=True
)

st.dataframe(
    shipping_data.round(2),
    use_container_width=True,
    hide_index=True
)

st.divider()


# =========================================================
# 22. CUSTOMER PROFITABILITY
# =========================================================

section_heading(
    "👥 Customer Profitability",
    "Top customer-country combinations ranked by gross profit."
)

customer_data = (
    filtered_df.groupby(["Customer ID", "Country/Region"])
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Total_Orders=("Order ID", "nunique")
    )
    .reset_index()
)

top_customers = customer_data.nlargest(
    10, "Gross_Profit"
).copy()

top_customers["Customer Label"] = (
    top_customers["Customer ID"].astype(str)
    + " • "
    + top_customers["Country/Region"]
)

customer_chart = px.bar(
    top_customers.sort_values("Gross_Profit"),
    x="Gross_Profit",
    y="Customer Label",
    orientation="h",
    color="Country/Region",
    hover_data=["Sales", "Total_Orders"],
    color_discrete_sequence=["#D5B477", "#B9A4F4"],
    labels={
        "Gross_Profit": "Gross Profit",
        "Customer Label": "Customer"
    }
)

st.plotly_chart(
    style_chart(customer_chart, 450),
    use_container_width=True
)

st.divider()


# =========================================================
# 23. COUNTRY PERFORMANCE
# =========================================================

section_heading(
    "🌐 Country-wise Performance",
    "Compare sales, profit, orders and customer reach."
)

country_data = (
    filtered_df.groupby("Country/Region")
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Orders=("Order ID", "nunique"),
        Customers=("Customer ID", "nunique")
    )
    .reset_index()
)

c1, c2 = st.columns([1.1, 0.9])

with c1:
    country_chart = px.bar(
        country_data,
        x="Country/Region",
        y=["Sales", "Gross_Profit"],
        barmode="group",
        color_discrete_sequence=["#D5B477", "#B9A4F4"],
        labels={
            "value": "Amount",
            "variable": "Metric"
        }
    )

    st.plotly_chart(
        style_chart(country_chart),
        use_container_width=True
    )

with c2:
    st.dataframe(
        country_data.round(2),
        use_container_width=True,
        hide_index=True
    )

st.divider()


# =========================================================
# 24. DETAILED PRODUCT PERFORMANCE
# =========================================================

section_heading(
    "📋 Detailed Product Performance",
    "Detailed product-level financial metrics and contribution."
)

display_product_data = product_data.sort_values(
    "Gross_Profit",
    ascending=False
).copy()

display_product_data = display_product_data.rename(
    columns={
        "Gross_Profit": "Gross Profit"
    }
)

st.dataframe(
    display_product_data.round(2),
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv_data,
    file_name="Nassau_Candy_Filtered_Data.csv",
    mime="text/csv"
)

st.divider()


# =========================================================
# 25. DATA QUALITY AND SHIPPING DATE OBSERVATION
# =========================================================

section_heading(
    "⚠️ Data Quality & Important Observation",
    "Important data limitations that should be considered during interpretation."
)

valid_shipping_days = df["Shipping Days"].dropna()

if not valid_shipping_days.empty:

    average_delay = valid_shipping_days.mean()
    median_delay = valid_shipping_days.median()
    min_delay = valid_shipping_days.min()
    max_delay = valid_shipping_days.max()

    st.markdown(
        f"""
        <div class="warning-card">
        <b>Unusually Long Order-to-Ship Date Gap</b><br><br>
        Average recorded date gap: <b>{average_delay:,.2f} days</b><br>
        Median recorded date gap: <b>{median_delay:,.2f} days</b><br>
        Minimum recorded date gap: <b>{min_delay:,.0f} days</b><br>
        Maximum recorded date gap: <b>{max_delay:,.0f} days</b><br><br>
        The supplied dataset contains unusually long gaps between
        Order Date and Ship Date. These dates should be verified
        with the data provider before drawing operational conclusions.
        No dates have been silently modified.
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("""
<div class="info-card">
<b>Data Source & Methodology</b><br><br>
Source: Company-provided Nassau Candy Distributor dataset.<br>
Analysis period: January 2024 – December 2025.<br>
Gross Margin = Gross Profit ÷ Sales × 100.<br>
Profit per Unit = Gross Profit ÷ Units.<br>
Revenue Contribution = Product Sales ÷ Total Sales × 100.<br>
Profit Contribution = Product Gross Profit ÷ Total Gross Profit × 100.<br>
All financial figures are calculated from the supplied dataset.<br>
Currency was not specified in the source data.
</div>
""", unsafe_allow_html=True)


# =========================================================
# 26. FOOTER
# =========================================================

st.divider()

st.markdown("""
<div style="text-align:center; padding:18px 0 8px 0;">
    <div style="color:#E0C18B; font-size:15px; font-weight:800;">
        🍬 NASSAU CANDY DISTRIBUTOR
    </div>
    <div style="color:#AEB7CF; font-size:12px; margin-top:7px;">
        Product Line Profitability & Margin Performance Analysis
    </div>
    <div style="color:#77839F; font-size:11px; margin-top:6px;">
        Business Intelligence Dashboard • 2024–2025
    </div>
</div>
""", unsafe_allow_html=True)
