from bs4 import BeautifulSoup
import requests
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")
SMTP_ADDRESS = os.getenv("SMTP_ADDRESS")

#URL = "https://appbrewery.github.io/instant_pot/"
URL_LIVE = "https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.363",
    "Accept-Language": "en-US;q=0.8,en;q=0.7",
    "Accept-Encoding": "gzip, deflate, br, zstd",

}

response = requests.get(URL_LIVE, headers=HEADERS)
soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify())


if response.status_code == 200:
    price = soup.find(name="span", class_="aok-offscreen").text


print(price)
BUY_PRICE = 200.00

# print(SMTP_ADDRESS, EMAIL, APP_PASSWORD)
# if price < BUY_PRICE:
#     print("Sending email...")
#     message = f"Instant Pot is now {price}. Buy now at {URL_LIVE}"

#     with smtplib.SMTP(SMTP_ADDRESS, port=587) as connection:
#         connection.starttls()
#         result = connection.login(user=EMAIL, password=APP_PASSWORD)
#         connection.sendmail(
#              from_addr=EMAIL,
#              to_addrs="juniormnunes@hotmail.com",
#             msg=f"Subject:Instant Pot Price Alert!\n\n{message}"

#         )
    