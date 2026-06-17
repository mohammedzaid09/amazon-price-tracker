import requests
from bs4 import BeautifulSoup
import smtplib
from dotenv import load_dotenv
import os

load_dotenv()


my_email = os.getenv("MY_EMAIL")
password = os.getenv("MY_PASSWORD")
email = os.getenv("TO_EMAIL")

headers = {"Accept-language":"en-IN,en-GB;q=0.9,en-US;q=0.8,en;q=0.7,ta;q=0.6,hi;q=0.5",
           "User-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"}

response = requests.get("https://appbrewery.github.io/instant_pot/", headers = headers)
soup = BeautifulSoup(response.text, "html.parser")
price = soup.find("span", class_="a-price-whole")
buy_price = float(price.text)

with smtplib.SMTP("smtp.gmail.com") as connection:
    connection.starttls()
    connection.login(my_email, password)
    connection.sendmail(
        from_addr=my_email,
        to_addrs=email,
        msg=f"Subject:Price alert on amazon!\n\n"
            f"Instant Pot Duo Plus 9-in-1 Electric Pressure Cooker, Slow Cooker, Rice Cooker, Steamer, Sauté, Yogurt Maker, Warmer & Sterilizer, Includes App With Over 800 Recipes, Stainless Steel, 3 Quart is now{buy_price}"
            f"\nhttps://appbrewery.github.io/instant_pot/".encode("utf-8")

    )
