import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"


OUTPUT_FILE = "headlines.txt"

def fetch_html(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print("Error fetching page:", e)
        return None

def parse_headlines(html):
    soup = BeautifulSoup(html, "html.parser")
    headlines = []

    for tag in soup.find_all(['h1', 'h2', 'h3']):
        text = tag.get_text(strip=True)
        if text and len(text) > 15:
            headlines.append(text)

    return headlines

def save_headlines(headlines):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for line in headlines:
            f.write(line + "\n")
    print(f"{len(headlines)} headlines saved to {OUTPUT_FILE}")

def main():
    html = fetch_html(URL)
    if html:
        headlines = parse_headlines(html)
        save_headlines(headlines)

if __name__ == "__main__":
    main()
