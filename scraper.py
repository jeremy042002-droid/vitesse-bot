import requests
from bs4 import BeautifulSoup

url = "https://www.voetbalprimeur.nl/clubs/vitesse"

html = requests.get(
    url,
    headers={
        "User-Agent": "Mozilla/5.0"
    }
).text

soup = BeautifulSoup(html, "html.parser")

for link in soup.find_all("a"):

    text = link.get_text(strip=True)

    if (
        len(text) > 40
        and "vitesse" not in text.lower()
        and "nieuws" not in text.lower()
    ):
        keywords = [
    "vitesse",
    "arnhem",
    "gelredome",
    "büttner",
    "hoogewerf",
    "rehm",
    "sterkhouders"
]

for link in soup.find_all("a"):

    text = link.get_text(strip=True)

    if len(text) < 30:
        continue

    if any(word in text.lower() for word in keywords):
        print(text)