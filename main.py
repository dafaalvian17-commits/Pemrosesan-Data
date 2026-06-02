from utils.extract import scrape_all_pages
from utils.transform import transform_data
from utils.load import (save_to_csv, save_to_google_sheets, save_to_postgresql)


def main():
    products = scrape_all_pages()

    cleaned_data = transform_data(products)

    print(cleaned_data.head())

    print("\nInformasi data:")
    cleaned_data.info()

    save_to_csv(cleaned_data)

    spreadsheet_id = "1aOCySB8L7-O5YM0kaoEH-yv8jhMhu3j-neOieqAChKs"

    save_to_google_sheets(cleaned_data, spreadsheet_id)

    db_url = "postgresql://postgres:root@localhost:5432/submission_pemda"

    save_to_postgresql(cleaned_data, db_url)


if __name__ == "__main__":
    main()