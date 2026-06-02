import pandas as pd


EXCHANGE_RATE = 16000


def transform_price(price):
    """
    Mengubah harga dolar menjadi rupiah.
    """
    try:
        if "Unavailable" in price:
            return None

        price = price.replace("$", "").strip()

        price = float(price)

        return float(price * EXCHANGE_RATE)

    except (ValueError, AttributeError):
        return None


def transform_rating(rating):
    """
    Mengambil nilai rating menjadi float.
    """
    try:
        rating = rating.replace("Rating: ⭐", "")
        rating = rating.replace("/ 5", "")
        rating = rating.strip()

        return float(rating)

    except (ValueError, AttributeError):
        return None


def transform_colors(colors):
    """
    Mengambil jumlah warna menjadi integer.
    """
    try:
        colors = colors.replace("Colors", "")
        colors = colors.strip()

        return int(colors)

    except (ValueError, AttributeError):
        return None


def transform_size(size):
    """
    Membersihkan teks size.
    """
    try:
        size = size.replace("Size:", "")
        return size.strip()

    except AttributeError:
        return None


def transform_gender(gender):
    """
    Membersihkan teks gender.
    """
    try:
        gender = gender.replace("Gender:", "")
        return gender.strip()

    except AttributeError:
        return None


def transform_data(data):
    """
    Membersihkan dan mentransformasi data hasil scraping.
    """
    try:
        df = pd.DataFrame(data)

        df["Price"] = df["Price"].apply(transform_price)
        df["Rating"] = df["Rating"].apply(transform_rating)
        df["Colors"] = df["Colors"].apply(transform_colors)
        df["Size"] = df["Size"].apply(transform_size)
        df["Gender"] = df["Gender"].apply(transform_gender)

        df = df.drop_duplicates()

        df = df.dropna()

        df = df[df["Title"] != "Unknown Product"]

        df["Title"] = df["Title"].astype(object)
        df["Price"] = df["Price"].astype(float)
        df["Size"] = df["Size"].astype(object)
        df["Gender"] = df["Gender"].astype(object)

        return df

    except Exception as error:
        print(f"Terjadi kesalahan saat transformasi data: {error}")

        return pd.DataFrame()