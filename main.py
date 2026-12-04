from bs4 import BeautifulSoup
import requests

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ------------------------ CONSTANTS ------------------------ #

ZILLOW_URL = "https://appbrewery.github.io/Zillow-Clone/"
GOOGLE_FORM_URL = "YOUR_GOOGLE_FORM_LINK"

# ------------------------ HEADERS ------------------------ #

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

# ------------------------ SCRAPING ------------------------ #

response = requests.get(
    ZILLOW_URL,
    headers=headers
)

soup = BeautifulSoup(response.text, "html.parser")

# ------------------------ LINKS ------------------------ #

all_links = []

links = soup.select(".StyledPropertyCardDataWrapper a")

for link in links:
    href = link.get("href")

    if href.startswith("http"):
        all_links.append(href)
    else:
        all_links.append(f"https://appbrewery.github.io{href}")

# ------------------------ PRICES ------------------------ #

all_prices = []

prices = soup.select(".PropertyCardDataArea span")

for price in prices:

    price_text = price.getText()

    # Handles:
    # $2,895+/mo
    # $2,895/mo
    # $2,895+ 1bd
    cleaned_price = (
        price_text
        .split("+")[0]
        .split("/")[0]
        .strip()
    )

    all_prices.append(cleaned_price)

# ------------------------ ADDRESSES ------------------------ #

all_addresses = []

addresses = soup.select("address")

for address in addresses:

    cleaned_address = (
        address.getText()
        .replace("\n", "")
        .replace("|", "")
        .strip()
    )

    all_addresses.append(cleaned_address)

print(len(all_links))
print(len(all_prices))
print(len(all_addresses))

# ------------------------ SELENIUM ------------------------ #

driver = webdriver.Chrome()

for address, price, link in zip(
        all_addresses,
        all_prices,
        all_links):

    driver.get(GOOGLE_FORM_URL)

    wait = WebDriverWait(driver, 10)

    text_boxes = wait.until(
        EC.presence_of_all_elements_located(
            (By.XPATH, '//input[@type="text"]')
        )
    )

    text_boxes[0].send_keys(address)
    text_boxes[1].send_keys(price)
    text_boxes[2].send_keys(link)

    submit_button = driver.find_element(
        By.XPATH,
        '//span[text()="Submit"]'
    )

    submit_button.click()

print("All entries submitted!")

driver.quit()