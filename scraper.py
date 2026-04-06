import requests
from bs4 import BeautifulSoup


def build_url(make, model, location, max_price, max_mileage):
    
    # URL structure for AutoTrader
    base_url = f"https://www.autotrader.ca/cars/{make}/{model}/"

    # Query parameters:
    # pRng = price range, oRng = mileage range
    # loc = location
    url = (
        f"{base_url}?rcp=15&rcs=0&srt=39&pRng=%2C{max_price}&oRng=%2C{max_mileage}"
        f"&prx=-1&loc={location.replace(' ', '%20')}&hprc=True&wcp=True&inMarket=advancedSearch"
    )

    return url


# Extract listings
def get_listings(url):

    # Headers so website treats request like a real browser
    headers = {"User-Agent": "Mozilla/5.0"}

    # Request to AutoTrader
    response = requests.get(url, headers=headers, timeout=15)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch URL. Status code: {response.status_code}")

    # Parse HTML content using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    listings = []

    titles = soup.find_all("span", class_="title-with-trim")
    prices = soup.find_all("span", class_="price-amount", id="price-amount-value")
    mileages = soup.find_all("span", class_="odometer-proximity")

    count = min(len(titles), len(prices), len(mileages))

    for i in range(count):
        listings.append({
            "Title": titles[i].get_text(strip=True),
            "Price": prices[i].get_text(strip=True),
            "Mileage": mileages[i].get_text(strip=True)
        })

    return listings