import streamlit as st
import plotly.express as px

from utils.style import apply_style
from utils.data_loader import DataLoader
from utils.query_manager import QueryManager

# =========================
# STYLE
# =========================

apply_style()

# =============================================
# COLOR PALETTE
# Cotton Candy : #E38792  (pink accent)
# Garnet       : #4E0A0B  (dark primary)
# Dusty White  : #F2EEE8  (background)
# Khaki        : #9DAD71  (green accent)
# =============================================

PALETTE_COLORS = [
    "#E38792",   # Cotton Candy
    "#4E0A0B",   # Garnet
    "#9DAD71",   # Khaki
    "#C2735C",   # Terracotta blend
    "#D4A5A5",   # Light rose
]

PALETTE_SCALE = [
    "#F2EEE8",   # Dusty White
    "#D4A5A5",   # Light rose
    "#E38792",   # Cotton Candy
    "#C2735C",   # Terracotta blend
    "#4E0A0B",   # Garnet
]

st.markdown("""
<style>

.kpi-card{
    background:white;
    border:1px solid rgba(78,10,11,0.12);
    border-radius:16px;
    padding:16px;
    text-align:center;
    box-shadow:0 2px 10px rgba(78,10,11,0.06);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.kpi-card:hover{
    transform: translateY(-2px);
    box-shadow:0 6px 18px rgba(78,10,11,0.12);
}

.kpi-title{
    color:#7A4044;
    font-size:14px;
    font-weight:600;
    letter-spacing:0.3px;
}

.kpi-value{
    color:#4E0A0B;
    font-size:30px;
    font-weight:800;
    margin-top:12px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# DATA
# =========================

import pandas as pd

df = DataLoader.load_data()

df["Order Date"] = pd.to_datetime(df["Order Date"])

# =========================
# SALES GROWTH
# =========================

monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
)

current_month = monthly_sales.iloc[-1]
previous_month = monthly_sales.iloc[-2]

growth = (
    (current_month - previous_month)
    / previous_month
) * 100

# =========================
# KPI DATA
# =========================

sales = QueryManager.total_sales(df)
orders = QueryManager.total_orders(df)
customers = QueryManager.total_customers(df)
products = QueryManager.total_products(df)

sales_million = sales / 1_000_000

# =========================
# TITLE
# =========================

st.title("📊 Dashboard")
st.caption("Overview of Superstore Sales Performance")

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# MAIN LAYOUT
# =========================

avg_order = sales / orders
avg_customer = sales / customers
orders_per_customer = orders / customers

left_col, right_col = st.columns([3.8, 1.2])

# ==================================
# LEFT SIDE
# ==================================

with left_col:

    # KPI
    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">💰 TOTAL SALES</div>
            <div class="kpi-value">${sales_million:.2f}M</div>
        </div>
        """, unsafe_allow_html=True)

    with k2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">🛒 TOTAL ORDERS</div>
            <div class="kpi-value">{orders:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with k3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">👥 CUSTOMERS</div>
            <div class="kpi-value">{customers:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with k4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">📦 PRODUCTS</div>
            <div class="kpi-value">{products:,}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)


    # CATEGORY + REGION

    c1, c2 = st.columns(2)

    with c1:

        with st.container(border=True):

            st.subheader("📦 Sales by Category")

            category_df = QueryManager.sales_by_category(df)

            fig = px.bar(
                category_df,
                x="Category",
                y="Sales",
                color="Sales",
                text_auto=".2s",
                color_continuous_scale=PALETTE_SCALE
            )

            fig.update_layout(
                height=250,
                coloraxis_showscale=False,
                margin=dict(l=10, r=10, t=20, b=10)
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

    with c2:

        with st.container(border=True):

            st.subheader("🌎 Sales by Region")

            region_df = (
                QueryManager.sales_by_region(df)
                .sort_values("Sales", ascending=False)
            )

            fig = px.pie(
                region_df,
                names="Region",
                values="Sales",
                hole=0.60,
                color_discrete_sequence=[
                    "#4E0A0B",
                    "#E38792",
                    "#9DAD71",
                    "#D4A5A5"
                ]
            )

            fig.update_traces(
                textposition="outside",
                textinfo="label+percent"
            )

            fig.update_layout(
                height=250,
                showlegend=False,
                margin=dict(l=10, r=10, t=20, b=10)
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

# ==================================
# RIGHT SIDE
# ==================================

with right_col:

    with st.container(border=True):

        st.markdown(
            """
            <h5 style="text-align:center; margin-top:0px; margin-bottom:8px;">
                💡 Key Insights
            </h5>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div style='
                text-align:center;
                background:rgba(227,135,146,0.12);
                border:1px solid rgba(227,135,146,0.40);
                border-radius:12px;
                padding:3px;
            '>
                <div style='font-size:14px'>📈 Sales Growth</div>
                <div style='font-size:18px;font-weight:700;color:#4E0A0B'>
                    {"▲" if growth >= 0 else "▼"} {abs(growth):.1f}%
                </div>
                <div style='font-size:12px;color:#7A4044'>
                    vs previous month
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div style='
                text-align:center;
                background:rgba(157,173,113,0.12);
                border:1px solid rgba(157,173,113,0.40);
                border-radius:12px;
                padding:3px;
            '>
                <div style='font-size:14px'>💰 Avg Order Value</div>
                <div style='font-size:18px;font-weight:700;color:#4E0A0B'>
                    ${avg_order:,.0f}
                </div>
                <div style='font-size:12px;color:#7A4044'>
                    per order
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div style='
                text-align:center;
                background:rgba(78,10,11,0.07);
                border:1px solid rgba(78,10,11,0.20);
                border-radius:12px;
                padding:3px;
            '>
                <div style='font-size:14px'>👤 Avg Customer Value</div>
                <div style='font-size:18px;font-weight:700;color:#4E0A0B'>
                    ${avg_customer:,.0f}
                </div>
                <div style='font-size:12px;color:#7A4044'>
                    per customer
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div style='
                text-align:center;
                background:rgba(212,165,165,0.15);
                border:1px solid rgba(212,165,165,0.45);
                border-radius:12px;
                padding:3px;
            '>
                <div style='font-size:14px'>🛒 Orders per Customer</div>
                <div style='font-size:18px;font-weight:700;color:#4E0A0B'>
                    {orders_per_customer:.1f}
                </div>
                <div style='font-size:12px;color:#7A4044'>
                    orders per customer
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.markdown("<br>", unsafe_allow_html=True)

## TOP 10 PRODUCTS
st.markdown("<br>", unsafe_allow_html=True)

with st.container(border=True):

    st.subheader("🏆 Top 10 Products")

    product_df = QueryManager.top_products(df)

    fig = px.bar(
        product_df.sort_values("Sales"),
        x="Sales",
        y="Product Name",
        orientation="h",
        color="Sales",
        text_auto=".2s",
        color_continuous_scale=PALETTE_SCALE
    )

    fig.update_layout(
        height=300,
        yaxis_title="",
        xaxis_title="Sales",
        coloraxis_showscale=False,
        margin=dict(l=10, r=10, t=20, b=10)
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# VISUAL ROW 2
# =========================

col4,col5 = st.columns([1, 1.4])

with col4:

    with st.container(border=True):

        st.subheader("👤 Sales by Segment")

        segment_df = QueryManager.sales_by_segment(df).sort_values("Sales", ascending=False)

        fig = px.pie(
            segment_df,
            names="Segment",
            values="Sales",
            hole=0.60,
            color_discrete_sequence=[
            "#4E0A0B",
            "#E38792",
            "#9DAD71"
            ]
        )

        fig.update_traces(
            textposition="outside",
            textinfo="label+percent"
        )

        fig.update_layout(
            height=250,
            showlegend=False,
            margin=dict(l=10, r=10, t=20, b=10)
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

with col5:

    with st.container(border=True):

        st.subheader("🚚 Sales by Ship Mode")

        ship_df = QueryManager.sales_by_ship_mode(df).sort_values("Sales", ascending=False)

        fig = px.bar(
            ship_df,
            x="Ship Mode",
            y="Sales",
            color="Sales",
            text_auto=".2s",
            color_continuous_scale=[
                "#F2EEE8",
                "#D4A5A5",
                "#E38792",
                "#4E0A0B"
            ]
        )

        fig.update_layout(
            height=250,
            coloraxis_showscale=False
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )