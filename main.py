import requests
from bs4 import BeautifulSoup
import csv
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def scrape_books(url, max_pages=5):
    """
    Scrape book titles and prices from books.toscrape.com.

    Args:
        url (str): The base URL to scrape.
        max_pages (int): Maximum number of pages to scrape.

    Returns:
        list: List of dictionaries with 'title' and 'price_gbp'.
    """
    books = []
    for page in range(1, max_pages + 1):
        try:
            response = requests.get(f"{url}/catalogue/page-{page}.html")
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            book_elements = soup.find_all('article', class_='product_pod')

            for book in book_elements:
                title = book.h3.a['title']
                price_text = book.find('p', class_='price_color').text
                price_gbp = float(price_text.replace('£', ''))
                books.append({'title': title, 'price_gbp': price_gbp})
        except requests.RequestException as e:
            print(f"Error scraping page {page}: {e}")
            break
    return books

def get_exchange_rate(api_url, api_key=None):
    """
    Fetch GBP to USD exchange rate.

    Args:
        api_url (str): The API URL.
        api_key (str): API key if required.

    Returns:
        float: Exchange rate.
    """
    try:
        params = {'access_key': api_key} if api_key else {}
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        data = response.json()
        return data['rates']['USD']
    except (requests.RequestException, KeyError) as e:
        print(f"Error fetching exchange rate: {e}")
        return None

def enrich_data(books, rate):
    """
    Enrich book data with USD prices.

    Args:
        books (list): List of book dictionaries.
        rate (float): GBP to USD exchange rate.

    Returns:
        list: Enriched list of dictionaries.
    """
    if rate is None:
        return books
    for book in books:
        book['price_usd'] = round(book['price_gbp'] * rate, 2)
    return books

def save_to_csv(data, filename):
    """
    Save data to CSV file.

    Args:
        data (list): List of dictionaries.
        filename (str): Output filename.
    """
    if not data:
        print("No data to save.")
        return
    keys = data[0].keys()
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)
    print(f"Data saved to {filename}")

def main():
    # Configuration
    base_url = "https://books.toscrape.com"
    api_url = "https://api.exchangerate-api.com/v4/latest/GBP"
    output_file = "books_data.csv"

    # Scrape data
    print("Scraping books...")
    books = scrape_books(base_url, max_pages=3)

    # Get exchange rate
    print("Fetching exchange rate...")
    rate = get_exchange_rate(api_url, api_key)

    # Enrich data
    print("Enriching data...")
    enriched_books = enrich_data(books, rate)

    # Save to CSV
    print("Saving data...")
    save_to_csv(enriched_books, output_file)

if __name__ == "__main__":
    main()