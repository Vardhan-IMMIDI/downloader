import requests
from bs4 import BeautifulSoup
from ddgs import DDGS
def get_news_links(query, sites=None, num_results=10):
    if sites:
        # Append site filters to the query
        site_filters = " OR ".join([f"site:{site}" for site in sites])
        query = f"{query} ({site_filters})"
    print(f"Searching for: {query}")
    return [r["href"] for r in DDGS().text(query, max_results=num_results)]
def extract_headlines(url):
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        headlines = []
        # Try to get headlines from <h1>, <h2>, <title>, etc.
        for tag in ['h1', 'h2', 'title']:
            for item in soup.find_all(tag):
                text = item.get_text(strip=True)
                if text and len(text) > 30:
                    headlines.append(text)
        return headlines[:3] # Limit to top 3
    except Exception as e:
        print(f"Failed to process {url}: {e}")
        return []
def main():
    topic = input("Enter a news topic to search for: ")
    use_site_filter = input("Limit search to specific websites? (y/n): ").lower() == 'y'
    sites = []
    if use_site_filter:
        print("Enter websites (e.g. bbc.com, cnn.com). Type 'done' when finished:")
        while True:
            site = input("Site: ").strip()
            if site.lower() == 'done':
                break
            if site:
                sites.append(site)
    links = get_news_links(topic, sites=sites, num_results=10)
    print("\n--- News Results ---\n")
    for link in links:
        print(f"URL: {link}")
        headlines = extract_headlines(link)
        for headline in headlines:
            print(f" - {headline}")
        print()
if __name__ == "__main__":
    main()
