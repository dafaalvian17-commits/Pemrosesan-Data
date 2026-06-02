import requests
from bs4 import BeautifulSoup
from datetime import datetime


BASE_URL = "https://fashion-studio.dicoding.dev"


def fetch_page(url):
    """
    Mengambil konten HTML dari sebuah halaman website.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return response.text

    except requests.exceptions.RequestException as error:
        print(f"Terjadi kesalahan saat mengambil halaman: {error}")
        return None


def extract_products(html):
    """
    Mengekstrak data produk dari HTML halaman website.
    """
    data_products = []

    soup = BeautifulSoup(html, "html.parser")

    product_cards = soup.find_all("div", class_="collection-card")

    for product in product_cards:
        try:
            title = product.find("h3", class_="product-title").text.strip()

            price_container = product.find("div", class_="price-container")
            price = price_container.text.strip()

            product_details = product.find("div", class_="product-details")
            detail_paragraphs = product_details.find_all("p")

            rating = detail_paragraphs[0].text.strip()
            colors = detail_paragraphs[1].text.strip()
            size = detail_paragraphs[2].text.strip()
            gender = detail_paragraphs[3].text.strip()

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            product_data = {
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Colors": colors,
                "Size": size,
                "Gender": gender,
                "Timestamp": timestamp
            }

            data_products.append(product_data)

        except AttributeError as error:
            print(f"Terjadi kesalahan saat parsing produk: {error}")

    return data_products


def scrape_all_pages():
    """
    Melakukan scraping untuk seluruh halaman website.
    """
    all_products = []

    for page in range(1, 51):
        try:
            if page == 1:
                url = BASE_URL
            else:
                url = f"{BASE_URL}/page{page}"

            print(f"Scraping halaman: {page}")

            html = fetch_page(url)

            if html:
                products = extract_products(html)
                all_products.extend(products)

        except Exception as error:
            print(f"Terjadi kesalahan pada halaman {page}: {error}")

    return all_products