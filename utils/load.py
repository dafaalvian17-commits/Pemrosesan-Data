from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from sqlalchemy import create_engine

def save_to_csv(dataframe, filename="products.csv"):
    """
    Menyimpan data ke file CSV.
    """
    try:
        dataframe.to_csv(filename, index=False)

        print(f"Data berhasil disimpan ke {filename}")

    except Exception as error:
        print(f"Terjadi kesalahan saat menyimpan CSV: {error}")


def save_to_google_sheets(dataframe, spreadsheet_id, range_name="Sheet1!A1"):
    """
    Menyimpan data ke Google Sheets.
    """
    try:
        scopes = ["https://www.googleapis.com/auth/spreadsheets"]

        credentials = Credentials.from_service_account_file(
            "google-sheets-api.json",
            scopes=scopes
        )

        service = build("sheets", "v4", credentials=credentials)

        sheet = service.spreadsheets()

        values = [dataframe.columns.tolist()] + dataframe.values.tolist()

        body = {
            "values": values
        }

        sheet.values().update(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption="RAW",
            body=body
        ).execute()

        print("Data berhasil disimpan ke Google Sheets")

    except Exception as error:
        print(f"Terjadi kesalahan saat menyimpan ke Google Sheets: {error}")


def save_to_postgresql(dataframe, db_url, table_name="products"):
    """
    Menyimpan data ke PostgreSQL.
    """
    try:
        engine = create_engine(db_url)

        dataframe.to_sql(
            table_name,
            engine,
            if_exists="replace",
            index=False
        )

        print("Data berhasil disimpan ke PostgreSQL")

    except Exception as error:
        print(f"Terjadi kesalahan saat menyimpan PostgreSQL: {error}")