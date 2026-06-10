import streamlit as st
import pandas as pd

from utils.style import apply_style
from utils.data_loader import DataLoader

apply_style()

df = DataLoader.load_data()

# =====================================
# HEADER
# =====================================

st.title("🗂️ Data Management")
st.caption("Superstore Sales Data Management and Exploration")

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs([
    "📄 View Data",
    "➕ Add Data",
    "⚙️ Manage Data"
])

# =====================================
# TAB 1
# VIEW DATA
# =====================================

with tab1:

    with st.container(border=True):

        search = st.text_input(
            "🔍 Search",
            placeholder="Search customers, products, cities..."
        )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        category = st.multiselect(
            "Category",
            sorted(df["Category"].dropna().unique())
        )

    with c2:
        region = st.multiselect(
            "Region",
            sorted(df["Region"].dropna().unique())
        )

    with c3:
        segment = st.multiselect(
            "Segment",
            sorted(df["Segment"].dropna().unique())
        )

    filtered_df = df.copy()

    if search:

        filtered_df = filtered_df[
            filtered_df.astype(str)
            .apply(
                lambda x: x.str.contains(
                    search,
                    case=False,
                    na=False
                )
            )
            .any(axis=1)
        ]

    if category:
        filtered_df = filtered_df[
            filtered_df["Category"].isin(category)
        ]

    if region:
        filtered_df = filtered_df[
            filtered_df["Region"].isin(region)
        ]

    if segment:
        filtered_df = filtered_df[
            filtered_df["Segment"].isin(segment)
        ]

    st.markdown("<br>", unsafe_allow_html=True)

    with st.container(border=True):

        st.subheader("📄 Dataset")

        display_df = filtered_df.copy()

        display_df["Order Date"] = (
            pd.to_datetime(display_df["Order Date"])
            .dt.strftime("%d/%m/%Y")
        )

        display_df["Ship Date"] = (
            pd.to_datetime(display_df["Ship Date"])
            .dt.strftime("%d/%m/%Y")
        )

        st.dataframe(
            display_df,
            width="stretch",
            height=500
        )

    st.markdown("<br>", unsafe_allow_html=True)

    cc1, cc2 = st.columns(2)

    with cc1:
        st.metric(
            "Total Rows",
            len(filtered_df)
        )

    with cc2:
        st.metric(
            "Total Columns",
            filtered_df.shape[1]
        )

# =====================================
# TAB 2
# ADD DATA
# =====================================

with tab2:

    with st.container(border=True):

        st.subheader("➕ Add New Record")

        with st.form("add_form"):

            order_id = st.text_input("Order ID")
            order_date = st.date_input("Order Date")
            ship_date = st.date_input("Ship Date")

            ship_mode = st.text_input("Ship Mode")
            customer_id = st.text_input("Customer ID")
            customer_name = st.text_input("Customer Name")

            segment = st.text_input("Segment")
            country = st.text_input("Country")
            city = st.text_input("City")

            state = st.text_input("State")
            postal_code = st.text_input("Postal Code")
            region = st.text_input("Region")

            product_id = st.text_input("Product ID")
            category = st.text_input("Category")
            sub_category = st.text_input("Sub-Category")

            product_name = st.text_input("Product Name")

            sales = st.number_input(
                "Sales",
                min_value=0.0
            )

            submit_add = st.form_submit_button(
                "💾 Save Data"
            )

            if submit_add:

                new_row = {
                    "Row ID": df["Row ID"].max() + 1,
                    "Order ID": order_id,
                    "Order Date": order_date,
                    "Ship Date": ship_date,
                    "Ship Mode": ship_mode,
                    "Customer ID": customer_id,
                    "Customer Name": customer_name,
                    "Segment": segment,
                    "Country": country,
                    "City": city,
                    "State": state,
                    "Postal Code": postal_code,
                    "Region": region,
                    "Product ID": product_id,
                    "Category": category,
                    "Sub-Category": sub_category,
                    "Product Name": product_name,
                    "Sales": sales
                }

                df_new = pd.concat(
                    [
                        df,
                        pd.DataFrame([new_row])
                    ],
                    ignore_index=True
                )

                DataLoader.save_data(df_new)

                st.success(
                    "Data added successfully."
                )

                st.rerun()

# =====================================
# TAB 3
# EDIT & DELETE
# =====================================

with tab3:

    with st.container(border=True):

        st.subheader("⚙️ Edit / Delete Record")

        temp_df = df.copy()

        temp_df = temp_df.dropna(subset=["Row ID"])

        temp_df["Record"] = (
            temp_df["Row ID"].astype(int).astype(str)
            + " | "
            + temp_df["Customer Name"].fillna("-").astype(str)
            + " | "
            + temp_df["Product Name"].fillna("-").astype(str)
        )

        record_options = temp_df["Record"].tolist()

        selected_record = st.selectbox(
            "Pilih Record",
            record_options
        )

        selected_row_id = int(
            str(selected_record).split(" | ")[0]
        )

        row = temp_df[
            temp_df["Row ID"] == selected_row_id
        ].iloc[0]

        with st.form("edit_form"):

            st.markdown("### Customer Information")

            customer_name = st.text_input(
                "Customer Name",
                row["Customer Name"]
            )

            customer_id = st.text_input(
                "Customer ID",
                row["Customer ID"]
            )

            segment = st.text_input(
                "Segment",
                row["Segment"]
            )

            st.markdown("### Location Information")

            city = st.text_input(
                "City",
                row["City"]
            )

            state = st.text_input(
                "State",
                row["State"]
            )

            region = st.text_input(
                "Region",
                row["Region"]
            )

            st.markdown("### Product Information")

            product_name = st.text_input(
                "Product Name",
                row["Product Name"]
            )

            category = st.text_input(
                "Category",
                row["Category"]
            )

            sub_category = st.text_input(
                "Sub-Category",
                row["Sub-Category"]
            )

            sales = st.number_input(
                "Sales",
                min_value=0.0,
                value=float(row["Sales"])
            )

            col1, col2 = st.columns(2)

            with col1:

                update_btn = st.form_submit_button(
                    "✏️ Update Data"
                )

            with col2:

                delete_btn = st.form_submit_button(
                    "🗑️ Delete Data"
                )

            # =====================
            # UPDATE
            # =====================

            if update_btn:

                idx = row.name

                df.loc[idx, "Customer Name"] = customer_name
                df.loc[idx, "Customer ID"] = customer_id
                df.loc[idx, "Segment"] = segment

                df.loc[idx, "City"] = city
                df.loc[idx, "State"] = state
                df.loc[idx, "Region"] = region

                df.loc[idx, "Product Name"] = product_name
                df.loc[idx, "Category"] = category
                df.loc[idx, "Sub-Category"] = sub_category

                df.loc[idx, "Sales"] = sales

                DataLoader.save_data(df)

                st.success(
                    "Data updated successfully."
                )

                st.rerun()

            # =====================
            # DELETE
            # =====================

            if delete_btn:

                df = df[
                    df["Row ID"] != selected_row_id
                ]

                DataLoader.save_data(df)

                st.success(
                    "Data deleted successfully."
                )

                st.rerun()
# =====================================
# RESET DATASET
# =====================================

st.markdown("<br>", unsafe_allow_html=True)

with st.container(border=True):

    st.subheader("🔄 Reset Dataset")

    st.warning(
        "All changes (Add, Edit, Delete) will be reverted to the original dataset."
    )

    if st.button(
        "🔄 Reset Dataset",
        type="primary",
        use_container_width=True
    ):

        DataLoader.reset_data()

        st.success(
            "Dataset reset successfully."
        )

        st.rerun()
                