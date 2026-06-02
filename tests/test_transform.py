import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd

from utils.transform import transform_data


def test_transform_data():
    """
    Menguji fungsi transform_data.
    """

    sample_data = [
        {
            "Title": "T-shirt 1",
            "Price": "$100.00",
            "Rating": "Rating: ⭐ 4.5 / 5",
            "Colors": "3 Colors",
            "Size": "Size: M",
            "Gender": "Gender: Men",
            "Timestamp": "2025-05-13 20:00:00"
        },
        {
            "Title": "Unknown Product",
            "Price": "$50.00",
            "Rating": "Rating: ⭐ Invalid Rating / 5",
            "Colors": "5 Colors",
            "Size": "Size: L",
            "Gender": "Gender: Women",
            "Timestamp": "2025-05-13 20:00:00"
        }
    ]

    dataframe = transform_data(sample_data)

    assert dataframe is not None
    assert isinstance(dataframe, pd.DataFrame)

    assert len(dataframe) == 1

    assert dataframe.iloc[0]["Title"] == "T-shirt 1"
    assert dataframe.iloc[0]["Price"] == 1600000.0
    assert dataframe.iloc[0]["Rating"] == 4.5
    assert dataframe.iloc[0]["Colors"] == 3
    assert dataframe.iloc[0]["Size"] == "M"
    assert dataframe.iloc[0]["Gender"] == "Men"


def test_transform_data_empty():
    """
    Menguji transform_data dengan data kosong.
    """

    result = transform_data([])

    assert isinstance(result, pd.DataFrame)
    assert result.empty