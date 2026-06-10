import streamlit as st
from utils.style import apply_style

st.set_page_config(
    page_title="Superstore Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_style()

# =========================
# HERO SECTION
# =========================

st.markdown("""
<style>

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(18px); }
    to   { opacity: 1; transform: translateY(0); }
}

.hero-wrapper {
    animation: fadeInUp 0.55s ease both;
    background: linear-gradient(135deg, #4E0A0B 0%, #7A1A1C 60%, #E38792 100%);
    border-radius: 20px;
    padding: 48px 48px 40px 48px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}

.hero-wrapper::before {
    content: "";
    position: absolute;
    top: -60px; right: -60px;
    width: 220px; height: 220px;
    background: rgba(242,238,232,0.07);
    border-radius: 50%;
}

.hero-wrapper::after {
    content: "";
    position: absolute;
    bottom: -80px; left: 30%;
    width: 300px; height: 300px;
    background: rgba(157,173,113,0.08);
    border-radius: 50%;
}

.hero-title {
    font-size: 38px;
    font-weight: 800;
    color: #F2EEE8;
    margin: 0 0 10px 0;
    letter-spacing: -0.5px;
    line-height: 1.2;
}

.hero-sub {
    font-size: 17px;
    color: rgba(242,238,232,0.80);
    margin: 0;
    font-weight: 400;
}

.hero-badge {
    display: inline-block;
    background: rgba(157,173,113,0.25);
    border: 1px solid rgba(157,173,113,0.50);
    color: #9DAD71;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.2px;
    padding: 4px 12px;
    border-radius: 20px;
    margin-bottom: 16px;
    text-transform: uppercase;
}

/* ---- nav cards ---- */
.nav-grid {
    display: flex;
    gap: 20px;
    margin-top: 8px;
    animation: fadeInUp 0.65s 0.15s ease both;
}

.nav-card {
    flex: 1;
    background: white;
    border: 1px solid rgba(78,10,11,0.10);
    border-radius: 16px;
    padding: 28px 22px;
    text-align: center;
    box-shadow: 0 2px 12px rgba(78,10,11,0.06);
    transition: transform 0.18s ease, box-shadow 0.18s ease;
    cursor: default;
}

.nav-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 28px rgba(78,10,11,0.13);
}

.nav-icon {
    font-size: 36px;
    margin-bottom: 12px;
}

.nav-title {
    font-size: 18px;
    font-weight: 700;
    color: #4E0A0B;
    margin-bottom: 6px;
}

.nav-desc {
    font-size: 13px;
    color: #7A4044;
    line-height: 1.55;
}

.nav-pill {
    display: inline-block;
    margin-top: 14px;
    background: rgba(227,135,146,0.15);
    border: 1px solid rgba(227,135,146,0.40);
    color: #4E0A0B;
    font-size: 11px;
    font-weight: 600;
    padding: 3px 12px;
    border-radius: 20px;
    letter-spacing: 0.4px;
}

/* ---- stat strip ---- */
.stat-strip {
    display: flex;
    gap: 16px;
    margin-top: 24px;
    animation: fadeInUp 0.65s 0.30s ease both;
}

.stat-box {
    flex: 1;
    background: linear-gradient(135deg, rgba(78,10,11,0.05), rgba(227,135,146,0.08));
    border: 1px solid rgba(78,10,11,0.10);
    border-radius: 14px;
    padding: 18px 16px;
    text-align: center;
}

.stat-num {
    font-size: 26px;
    font-weight: 800;
    color: #4E0A0B;
}

.stat-label {
    font-size: 12px;
    color: #7A4044;
    margin-top: 4px;
    font-weight: 500;
    letter-spacing: 0.3px;
}

</style>

<div class="hero-wrapper">
    <div class="hero-badge">📊 Sales Intelligence Platform</div>
    <div class="hero-title">Superstore Sales<br>Dashboard</div>
    <p class="hero-sub">Explore your business data with powerful analytics, interactive charts, and actionable insights — all in one place.</p>
</div>

<div class="nav-grid">
    <div class="nav-card">
        <div class="nav-icon">📈</div>
        <div class="nav-title">Analytics</div>
        <div class="nav-desc">Sales trends, sub-category breakdown, shipping analysis, and customer frequency charts.</div>
        <span class="nav-pill">Advanced Charts</span>
    </div>
    <div class="nav-card">
        <div class="nav-icon">📊</div>
        <div class="nav-title">Dashboard</div>
        <div class="nav-desc">KPI overview, top products, regional breakdown, and key business insights at a glance.</div>
        <span class="nav-pill">KPI Overview</span>
    </div>
    <div class="nav-card">
        <div class="nav-icon">🗂️</div>
        <div class="nav-title">Data Management</div>
        <div class="nav-desc">View, search, filter, add, edit, and delete records directly from the Superstore dataset.</div>
        <span class="nav-pill">CRUD Operations</span>
    </div>
</div>

<div class="stat-strip">
    <div class="stat-box">
        <div class="stat-num">9,994</div>
        <div class="stat-label">Total Orders</div>
    </div>
    <div class="stat-box">
        <div class="stat-num">793</div>
        <div class="stat-label">Customers</div>
    </div>
    <div class="stat-box">
        <div class="stat-num">$2.30M</div>
        <div class="stat-label">Total Revenue</div>
    </div>
    <div class="stat-box">
        <div class="stat-num">1,862</div>
        <div class="stat-label">Products</div>
    </div>
    <div class="stat-box">
        <div class="stat-num">4</div>
        <div class="stat-label">Regions</div>
    </div>
</div>
""", unsafe_allow_html=True)
