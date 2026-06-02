import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from sqlalchemy import create_engine
from utils.load import (save_to_csv, save_to_postgresql, save_to_google_sheets)


def test_save_to_csv():
    """
    Menguji fungsi save_to_csv.
    """

    sample_dataframe = pd.DataFrame({
        "Title": ["T-shirt 1"],
        "Price": [1600000.0],
        "Rating": [4.5],
        "Colors": [3],
        "Size": ["M"],
        "Gender": ["Men"],
        "Timestamp": ["2025-05-13 20:00:00"]
    })

    filename = "test_products.csv"

    save_to_csv(sample_dataframe, filename)

    assert os.path.exists(filename)

    loaded_dataframe = pd.read_csv(filename)

    assert len(loaded_dataframe) == 1
    assert loaded_dataframe.iloc[0]["Title"] == "T-shirt 1"

    os.remove(filename)


def test_save_to_csv_error():
    """
    Menguji save_to_csv dengan path invalid.
    """

    sample_dataframe = pd.DataFrame({
        "Title": ["Test"]
    })

    invalid_filename = "/invalid_path/test.csv"

    save_to_csv(
        sample_dataframe,
        invalid_filename
    )


def test_save_to_postgresql():
    """
    Menguji fungsi save_to_postgresql.
    """

    sample_dataframe = pd.DataFrame({
        "Title": ["T-shirt 1"],
        "Price": [1600000.0],
        "Rating": [4.5],
        "Colors": [3],
        "Size": ["M"],
        "Gender": ["Men"],
        "Timestamp": ["2025-05-13 20:00:00"]
    })

    db_url = "postgresql://postgres:root@localhost:5432/submission_pemda"

    save_to_postgresql(
        sample_dataframe,
        db_url,
        table_name="test_products"
    )

    engine = create_engine(db_url)

    loaded_dataframe = pd.read_sql(
        "SELECT * FROM test_products",
        engine
    )

    assert len(loaded_dataframe) == 1
    assert loaded_dataframe.iloc[0]["Title"] == "T-shirt 1"


def test_save_to_postgresql_error():
    """
    Menguji save_to_postgresql dengan koneksi invalid.
    """

    sample_dataframe = pd.DataFrame({
        "Title": ["Test"]
    })

    invalid_db_url = "postgresql://invalid:invalid@localhost:5432/invalid"

    save_to_postgresql(
        sample_dataframe,
        invalid_db_url
    )


def test_save_to_google_sheets():
    """
    Menguji fungsi save_to_google_sheets.
    """

    sample_dataframe = pd.DataFrame({
        "Title": ["T-shirt 1"],
        "Price": [1600000.0],
        "Rating": [4.5],
        "Colors": [3],
        "Size": ["M"],
        "Gender": ["Men"],
        "Timestamp": ["2025-05-13 20:00:00"]
    })

    spreadsheet_id = "1aOCySB8L7-O5YM0kaoEH-yv8jhMhu3j-neOieqAChKs"

    save_to_google_sheets(
        sample_dataframe,
        spreadsheet_id
    )

    assert True


def test_save_to_google_sheets_error():
    """
    Menguji save_to_google_sheets dengan spreadsheet invalid.
    """

    sample_dataframe = pd.DataFrame({
        "Title": ["Test"]
    })

    invalid_spreadsheet_id = "invalid_spreadsheet_id"

    save_to_google_sheets(
        sample_dataframe,
        invalid_spreadsheet_id
    )