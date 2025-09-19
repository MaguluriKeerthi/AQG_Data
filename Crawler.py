import requests
from bs4 import BeautifulSoup
import pandas as pd

def crawl_wikipedia_article(url, output_filename="dataset_computer_vision.csv"):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/122.0.0.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Failed to fetch page: Status code = {response.status_code}")
        return
    
    soup = BeautifulSoup(response.text, "html.parser")
    
    paragraphs = []
    for p in soup.find_all("p"):
        text = p.get_text().strip()
        if text:
            paragraphs.append(text)
    
    if not paragraphs:
        print("⚠ No paragraphs found on the page.")
        return
    
    df = pd.DataFrame(paragraphs, columns=["text"])
    df.to_csv(output_filename, index=False, encoding="utf-8")
    print(f"✅ Saved {len(paragraphs)} paragraphs to {output_filename}")

if __name__ == "__main__":
    url = "https://en.wikipedia.org/wiki/Computer_vision"
    crawl_wikipedia_article(url)
