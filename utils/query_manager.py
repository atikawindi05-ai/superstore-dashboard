from unittest import result

import pandas as pd

class QueryManager:

    @staticmethod
    def total_sales(df):
        return round(df['Sales'].sum(), 2)

    @staticmethod
    def total_orders(df):
        return df['Order ID'].nunique()

    @staticmethod
    def total_customers(df):
        return df['Customer ID'].nunique()

    @staticmethod
    def total_products(df):
        return df['Product ID'].nunique()

    @staticmethod
    def sales_by_category(df):
        return (
            df.groupby('Category')['Sales']
            .sum()
            .reset_index()
            .sort_values(by='Sales', ascending=False)
        )

    @staticmethod
    def sales_by_subcategory(df):
        return (
            df.groupby('Sub-Category')['Sales']
            .sum()
            .reset_index()
            .sort_values(by='Sales', ascending=False)
        )

    @staticmethod
    def sales_by_region(df):
        return (
            df.groupby('Region')['Sales']
            .sum()
            .reset_index()
            .sort_values(by='Sales', ascending=False)
        )

    @staticmethod
    def top_5_states_by_sales(df):

        result = (
            df.groupby("State")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
            .reset_index()
        )

        result.columns = ["State", "Sales"]

        return result

    @staticmethod
    def sales_by_segment(df):
        return (
            df.groupby('Segment')['Sales']
            .sum()
            .reset_index()
            .sort_values(by='Sales', ascending=False)
        )

    @staticmethod
    def sales_by_ship_mode(df):
        return (
            df.groupby('Ship Mode')['Sales']
            .sum()
            .reset_index()
            .sort_values(by='Sales', ascending=False)
        )

    @staticmethod
    def top_customers_by_frequency(df):

        return (
            df.groupby("Customer Name")["Order ID"]
            .nunique()
            .reset_index(name="Orders")
            .sort_values("Orders", ascending=False)
            .head(10)
        )

    @staticmethod
    def top_products(df, n=10):
        return (
            df.groupby('Product Name')['Sales']
            .sum()
            .reset_index()
            .sort_values(
                by='Sales',
                ascending=False
            )
            .head(n)
        )

    @staticmethod
    def monthly_sales(df):

        temp = df.copy()

        temp['Month'] = (
            temp['Order Date']
            .dt.to_period('M')
        )

        result = (
            temp.groupby('Month')['Sales']
            .sum()
            .reset_index()
        )

        result['Month'] = (
            result['Month']
            .astype(str)
        )

        return result

    @staticmethod
    def segment_category_heatmap(df):

        return (
            df.pivot_table(
                values='Sales',
                index='Segment',
                columns='Category',
                aggfunc='sum',
                fill_value=0
            )
        )
        
    @staticmethod
    def avg_order_value_by_ship_mode(df):

        order_ship_df = (
            df.groupby(["Ship Mode", "Order ID"])["Sales"]
            .sum()
            .reset_index()
        )

        return (
            order_ship_df.groupby("Ship Mode")["Sales"]
            .mean()
            .reset_index(name="Avg Order Value")
            .sort_values("Avg Order Value", ascending=False)
        )
        
    @staticmethod
    def shipping_volume_by_day(df):

        temp = df.copy()
        temp["Ship Date"] = pd.to_datetime(temp["Ship Date"])

        day_order = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ]

        result = (
            temp.groupby(
                temp["Ship Date"].dt.day_name()
            )["Order ID"]
            .nunique()
            .reset_index(name="Total Orders")
        )

        result.columns = ["Day", "Total Orders"]

        result["Day"] = pd.Categorical(
            result["Day"],
            categories=day_order,
            ordered=True
        )

        return result.sort_values("Day")