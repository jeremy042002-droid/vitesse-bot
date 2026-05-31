import requests
from bs4 import BeautifulSoup

url = "https://www.voetbalprimeur.nl/clubs/vitesse"

html = requests.get(url).text

soup = BeautifulSoup(html, "html.parser")

for title in soup.find_all(["h1", "h2", "h3"]):
    text = title.get_text(strip=True)

    if len(text) > 20:
        print(text)