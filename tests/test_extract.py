import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.extract import scrape_all_pages


def test_scrape_all_pages():
    """
    Menguji fungsi scrape_all_pages.
    """

    result = scrape_all_pages()

    assert result is not None
    assert isinstance(result, list)
    assert len(result) > 0

    first_product = result[0]

    assert "Title" in first_product
    assert "Price" in first_product
    assert "Rating" in first_product
    assert "Colors" in first_product
    assert "Size" in first_product
    assert "Gender" in first_product
    assert "Timestamp" in first_product