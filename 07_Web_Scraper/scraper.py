import requests
from bs4 import BeautifulSoup

URL = "http://quotes.toscrape.com"

print(f"--- Scraping Quotes from {URL} ---\n")

try:
    # 1. Grab raw HTML code from the web
    response = requests.get(URL)
    
    # 2. Convert it into a searchable Python object
    soup = BeautifulSoup(response.text, "html.parser")
    
    # 3. Target all boxes containing a quote
    quote_elements = soup.find_all("div", class_="quote")
    
    # 4. Print the top 5 quotes cleanly
    for i, element in enumerate(quote_elements[:5], start=1):
        text = element.find("span", class_="text").text
        author = element.find("small", class_="author").text
        
        print(f"{i}. {text}")
        print(f"   — {author}\n")

except Exception as e:
    print(f"❌ An error occurred: {e}")