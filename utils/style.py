import streamlit as st

# =============================================
# COLOR PALETTE
# Cotton Candy : #E38792
# Garnet       : #4E0A0B
# Dusty White  : #F2EEE8
# Khaki        : #9DAD71
# =============================================

def apply_style():

    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* =========================
       MAIN
    ========================= */

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp{
        background:#F2EEE8;
    }

    .block-container{
        padding-top:0rem !important;
        padding-left:2rem !important;
        padding-right:2rem !important;
    }

    /* =========================
       HIDE STREAMLIT UI CHROME
    ========================= */

    /* Hide hamburger menu */
    #MainMenu {
        visibility: hidden;
    }

    /* Hide footer */
    footer {
        visibility: hidden;
    }

    /* Hide the Deploy button & toolbar but keep sidebar toggle intact */
    div[data-testid="stToolbar"] {
        visibility: hidden;
    }

    /* Keep header transparent but DON'T set height:0 (it hides sidebar toggle) */
    header[data-testid="stHeader"] {
        background: transparent !important;
        box-shadow: none !important;
    }

    /* Hide only the inner header content, not the whole header */
    header[data-testid="stHeader"] > div:first-child {
        visibility: hidden;
    }

    /* Make sure sidebar toggle button stays visible */
    button[data-testid="collapsedControl"],
    button[kind="header"] {
        visibility: visible !important;
        opacity: 1 !important;
    }

    /* =========================
       SIDEBAR
    ========================= */

    section[data-testid="stSidebar"]{
        background:#4E0A0B !important;
        border-right: none !important;
        width:260px !important;
        min-width:260px !important;
        display: block !important;
        visibility: visible !important;
        transform: none !important;
        margin-left: 0 !important;
        transition: none !important;
    }

    section[data-testid="stSidebar"] *{
        color:#F2EEE8 !important;
    }

    section[data-testid="stSidebar"]::before{
        content:"📊 SUPERSTORE SALES";
        display:block;
        font-size:20px;
        font-weight:700;
        padding:20px 18px 18px 18px;
        color:#F2EEE8;
        letter-spacing:0.5px;
    }

    /* Menu */

    [data-testid="stSidebarNav"]{
        padding-top:5px;
    }

    [data-testid="stSidebarNav"] a{
        border-radius:12px;
        margin-bottom:6px;
        padding:8px 12px;
        transition:0.2s;
    }

    [data-testid="stSidebarNav"] a:hover{
        background:rgba(227,135,146,0.25);
    }

    [data-testid="stSidebarNav"] span{
        font-size:15px;
        font-weight:600;
    }

    /* =========================
       SIDEBAR FOOTER
    ========================= */

    .sidebar-footer{
        position:fixed;
        bottom:20px;
        left:20px;
        width:220px;
        color:#F2EEE8;
        font-size:13px;
        line-height:1.6;
        opacity:0.95;
    }

    .sidebar-footer hr{
        border:none;
        border-top:1px solid rgba(242,238,232,0.25);
        margin-bottom:12px;
    }

    .online-dot{
        color:#9DAD71 !important;
        font-size:14px;
        font-weight:bold;
    }

    /* =========================
       TABS
    ========================= */

    button[data-baseweb="tab"]{
        color:#4E0A0B !important;
        font-weight:600 !important;
    }

    button[data-baseweb="tab"][aria-selected="true"]{
        border-bottom:2px solid #E38792 !important;
        color:#4E0A0B !important;
    }

    /* =========================
       INPUTS & WIDGETS
    ========================= */

    div[data-testid="stTextInput"] input:focus,
    div[data-testid="stNumberInput"] input:focus {
        border-color:#E38792 !important;
        box-shadow:0 0 0 2px rgba(227,135,146,0.25) !important;
    }

    </style>
    """, unsafe_allow_html=True)

    st.sidebar.markdown(
        """
        <div class="sidebar-footer">
            <hr>
            <b>👤 Admin Panel</b><br>
            Superstore Sales Analytics<br>
            <span class="online-dot">●</span> Online
        </div>
        """,
        unsafe_allow_html=True
    )