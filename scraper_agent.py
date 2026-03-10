import requests
from bs4 import BeautifulSoup

# This script is a 'Vibe Coded' Lead Gen Agent
def lead_scraper(url):
    print(f"🤖 Agent starting: Scraping {url}...")
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # We are looking for the property price and address
        # Note: In a real task, me (Gemini) would help you find these tags
        price = soup.find('span', {'data-testid': 'price'})
        address = soup.find('h1')

        data = {
            "Price": price.text if price else "N/A",
            "Address": address.text if address else "N/A",
            "Status": "Scraped by AI Agent"
        }
        
        print(f"✅ Success! Found: {data['Price']} at {data['Address']}")
        return data

    except Exception as e:
        print(f"❌ Error: {e}")

# Example Run
test_url = "https://www.zillow.com/homedetails/example-property"
lead_scraper(test_url)