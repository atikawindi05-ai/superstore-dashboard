import pandas as pd
import shutil

CSV_PATH = "superstore sales.csv"
BACKUP_PATH = "superstore sales_backup.csv"

class DataLoader:

    @staticmethod
    def load_data():

        df = pd.read_csv(
            CSV_PATH,
            sep=";"
        )

        df = df.dropna(how="all")

        df.columns = df.columns.str.strip()

        df["Sales"] = pd.to_numeric(
            df["Sales"],
            errors="coerce"
        )

        df["Order Date"] = pd.to_datetime(
            df["Order Date"],
            dayfirst=True,
            errors="coerce"
        )

        df["Ship Date"] = pd.to_datetime(
            df["Ship Date"],
            dayfirst=True,
            errors="coerce"
        )

        df = df.reset_index(drop=True)

        return df

    @staticmethod
    def save_data(df):

        temp = df.copy()

        temp["Order Date"] = (
            pd.to_datetime(temp["Order Date"])
            .dt.strftime("%d/%m/%Y")
        )

        temp["Ship Date"] = (
            pd.to_datetime(temp["Ship Date"])
            .dt.strftime("%d/%m/%Y")
        )

        temp.to_csv(
            CSV_PATH,
            sep=";",
            index=False
        )

    @staticmethod
    def reset_data():

        shutil.copy(
            BACKUP_PATH,
            CSV_PATH
        )