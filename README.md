# Web Scraping and API Integration Project

## Project Overview

This project demonstrates web scraping and API integration by collecting book data from a public website and enriching it with currency conversion information from a public API. The final combined data is saved to a CSV file.

## Purpose

The goal of this project is to:
- Perform web scraping from books.toscrape.com to collect book titles and prices (in GBP)
- Integrate with the ExchangeRate-API to get current GBP to USD exchange rates
- Merge the scraped data with API data to provide prices in USD
- Save the enriched data to a CSV file
- Follow best practices for code quality, documentation, and project structure

## Libraries Used

- `requests`: For making HTTP requests to websites and APIs
- `beautifulsoup4`: For parsing HTML content from web pages
- `python-dotenv`: For loading environment variables (optional, for API keys)

## How to Run the Project

1. **Clone or download the repository**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **(Optional) Set up environment variables:**
   If you have an API key for the exchange rate service, create a `.env` file:
   ```
   EXCHANGE_API_KEY=your_api_key_here
   ```
   Note: The free tier of ExchangeRate-API works without a key.

4. **Run the main script:**
   ```bash
   python main.py
   ```

5. **Check the output:**
   The script will generate a `books_data.csv` file with the scraped and enriched data.

## Project Structure

- `main.py`: Main execution script containing all functions
- `requirements.txt`: List of Python dependencies
- `README.md`: This documentation file
- `books_data.csv`: Output file (generated after running)

## Functions Overview

- `scrape_books(url, max_pages)`: Scrapes book titles and prices from the website
- `get_exchange_rate(api_url, api_key)`: Fetches current exchange rate from API
- `enrich_data(books, rate)`: Adds USD prices to the book data
- `save_to_csv(data, filename)`: Saves the final data to a CSV file

## Example Output

The `books_data.csv` file will contain columns:
- title: Book title
- price_gbp: Price in British Pounds
- price_usd: Price in US Dollars (if exchange rate was successfully fetched)

Example row:
```
title,price_gbp,price_usd
"A Light in the Attic",51.77,65.42
```

## Error Handling

The code includes error handling for:
- HTTP request failures during scraping
- Missing HTML elements
- API request failures
- Missing exchange rate data

## GitHub Readiness

This project is structured for easy publication on GitHub:
- Clear project structure
- Comprehensive README
- Well-documented code with docstrings
- Dependency management with requirements.txt

Example commit messages:
- "Initial commit: Add web scraping and API integration code"
- "Add requirements.txt and README.md"
- "Improve error handling in scraping function"
- "Add CSV export functionality"

## Notes

- The scraping targets books.toscrape.com, a site designed for web scraping practice
- The project respects robots.txt and website terms of service
- API calls are made to free public endpoints
- No sensitive data is hardcoded; API keys can be stored in environment variables