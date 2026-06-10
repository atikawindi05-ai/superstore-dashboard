import streamlit as st
import plotly.express as px

from utils.style import apply_style
from utils.data_loader import DataLoader
from utils.query_manager import QueryManager

# =====================================
# STYLE
# =====================================

apply_style()

# =====================================
# DATA
# =====================================

df = DataLoader.load_data()

# =====================================
# COLOR PALETTE
# =====================================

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
# =====================================
# HEADER
# =====================================

st.title("📈 Analytics")
st.caption("Advanced Superstore Sales Analysis")

st.markdown("<br>", unsafe_allow_html=True)

# =====================================
# ROW 1
# Sales Trend
# =====================================

with st.container(border=True):

    st.subheader("📈 Sales Trend Over Time")

    trend_df = QueryManager.monthly_sales(df)

    fig = px.line(
        trend_df,
        x="Month",
        y="Sales",
        markers=True
    )

    fig.update_traces(
        line_color="#E38792",
        marker_color="#4E0A0B",
        fill="tozeroy",
        fillcolor="rgba(227,135,146,0.15)"
    )

    fig.update_layout(
        height=250,
        margin=dict(l=10, r=10, t=20, b=10)
    )

    st.plotly_chart(fig, width="stretch")

# =====================================
# SPACING
# =====================================

st.markdown("<br>", unsafe_allow_html=True)

# =====================================
# ROW 2
# Sales by Sub Category & Top 5 States by Sales
# =====================================

col1, col2 = st.columns([1.5, 0.9])

# -------------------------
# Sales by Sub Category
# -------------------------

with col1:

    with st.container(border=True):

        st.subheader("📦 Sales by Sub Category")

        sub_df = QueryManager.sales_by_subcategory(df)

        fig = px.bar(
            sub_df,
            x="Sales",
            y="Sub-Category",
            orientation="h",
            color="Sales",
            color_continuous_scale=PALETTE_SCALE
        )

        fig.update_layout(
            height=250,
            margin=dict(l=10, r=10, t=20, b=10),
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )
        
# -------------------------
# Top 5 States By Sales
# -------------------------

with col2:
    
    top_states = QueryManager.top_5_states_by_sales(df)

    with st.container(border=True):

        st.subheader("📍 Top 5 States by Sales")

        for idx, row in top_states.iterrows():

            st.markdown(
                f"""
                <div style="
                    display:flex;
                    justify-content:space-between;
                    align-items:center;
                    padding:9px 11px;
                    margin-bottom:8px;
                    border:1px solid rgba(78,10,11,0.15);
                    border-radius:10px;
                    background:white;
                ">
                    <div>
                        <b>{idx+1}. {row['State']}</b>
                    </div>
                    <div style="
                        color:#4E0A0B;
                        font-weight:620;
                    ">
                        ${row['Sales']:,.0f}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

# =====================================
# SPACING
# =====================================

st.markdown("<br>", unsafe_allow_html=True)

# =====================================
# ROW 3
# Shipping Volume by Day & Most Frequent Customers
# =====================================

col3, col4 = st.columns([1.1, 1.1]) 

# -------------------------
# Shipping Volume by Day of Week
# -------------------------

with col3:

    with st.container(border=True):

        st.subheader("🚚 Shipping Volume by Day")

        shipping_df = QueryManager.shipping_volume_by_day(df)

        fig = px.pie(
            shipping_df,
            names="Day",
            values="Total Orders",
            hole=0.60,
            color_discrete_sequence=[
                "#4E0A0B",
                "#7A1A1C",
                "#E38792",
                "#9DAD71",
                "#C2735C",
                "#D4A5A5",
                "#F2EEE8"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        fig.update_layout(
            height=250,
            showlegend=True,
            margin=dict(l=10, r=10, t=20, b=10)
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )
        
# -------------------------
# Most Frequent Customers
# -------------------------

with col4:

    with st.container(border=True):

        st.subheader("⭐ Most Frequent Customers")

        customer_df = QueryManager.top_customers_by_frequency(df)

        fig = px.bar(
            customer_df,
            x="Customer Name",
            y="Orders",
            color="Orders",
            text_auto=True,
            color_continuous_scale=PALETTE_SCALE
        )

        fig.update_layout(
            height=250,
            xaxis_title="Customer",
            yaxis_title="Number of Orders",
            coloraxis_showscale=False,
            xaxis_tickangle=-45,
            margin=dict(l=10, r=10, t=20, b=80)
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

# =====================================
# SPACING
# =====================================

st.markdown("<br>", unsafe_allow_html=True)

# =====================================
# ROW 4
# Average Order Value by Ship Mode & Customer Segment vs Category
# =====================================

col5, col6 = st.columns([1.1, 1.1])

# -------------------------
# Average Order Value by Ship Mode
# -------------------------

with col5:

    with st.container(border=True):

        st.subheader("🚚 Average Order Value by Ship Mode")

        ship_aov_df = QueryManager.avg_order_value_by_ship_mode(df)

        fig = px.bar(
            ship_aov_df,
            x="Avg Order Value",
            y="Ship Mode",
            orientation="h",
            color="Avg Order Value",
            text_auto=".2s",
            color_continuous_scale=PALETTE_SCALE
        )

        fig.update_layout(
            height=250,
            xaxis_title="Average Order Value ($)",
            yaxis_title="",
            coloraxis_showscale=False,
            margin=dict(l=10, r=10, t=20, b=10)
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

# -------------------------
# Customer Segment vs Category
# -------------------------

with col6:

    with st.container(border=True):

        st.subheader("🔥 Customer Segment vs Category")

        heatmap_df = QueryManager.segment_category_heatmap(df)

        fig = px.imshow(
            heatmap_df,
            text_auto=".2s",
            color_continuous_scale=PALETTE_SCALE,
            aspect="auto"
        )

        fig.update_layout(
            height=250,
            margin=dict(l=10, r=10, t=20, b=10),
            coloraxis_colorbar_title="Sales"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )
