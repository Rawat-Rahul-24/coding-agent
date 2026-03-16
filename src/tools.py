import requests
from bs4 import BeautifulSoup


def web_search(query):

    url = f"https://duckduckgo.com/html/?q={query}"

    r = requests.get(url)

    soup = BeautifulSoup(r.text, "html.parser")

    links = []

    for a in soup.select(".result__a")[:3]:

        links.append(a["href"])

    return links

def fetch_page(url):

    r = requests.get(url)

    soup = BeautifulSoup(r.text, "html.parser")

    text = soup.get_text()

    return text[:2000]
