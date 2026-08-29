import requests
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv("/opt/airflow/.env")
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_URL = "https://finnhub.io/api/v1/quote"
SYMBOL = "AAPL"


def fetch_data():
    if not API_KEY:
        raise RuntimeError("API_KEY is not set in the environment.")

    try:
        response = requests.get(
            API_URL,
            params={"symbol": SYMBOL, "token": API_KEY},
            timeout=10,
        )
    except requests.RequestException as error:
        raise RuntimeError(f"Error connecting to Finnhub: {error}") from error

    if response.status_code != 200:
        raise RuntimeError(
            f"Error fetching {SYMBOL}: {response.status_code} - {response.text}"
        )

    return response.json()


def print_data(data):
    quote_time = data.get("t")
    formatted_time = (
        datetime.fromtimestamp(quote_time).strftime("%Y-%m-%d %H:%M:%S")
        if quote_time
        else "Unavailable"
    )

    print(f"\nStock information for {SYMBOL}")
    print(f"Current price: ${data.get('c', 'Unavailable')}")
    print(f"Change: ${data.get('d', 'Unavailable')}")
    print(f"Percentage change: {data.get('dp', 'Unavailable')}%")
    print(f"Day high: ${data.get('h', 'Unavailable')}")
    print(f"Day low: ${data.get('l', 'Unavailable')}")
    print(f"Opening price: ${data.get('o', 'Unavailable')}")
    print(f"Previous closing price: ${data.get('pc', 'Unavailable')}")
    print(f"Quote time: {formatted_time}")


if __name__ == "__main__":
    print_data(fetch_data())

def mock_fetch_data():
    """Fetch the current quote while preserving the existing pipeline API."""
    return fetch_data()