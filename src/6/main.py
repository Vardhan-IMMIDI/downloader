# Uses Google News RSS: no API key and no extra packages.
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET

topic = input("Enter a news topic: ").strip()
sites = input("Limit to sites (comma separated, blank for all): ").strip()
query = topic
if sites:
    query += " (" + " OR ".join("site:" + s.strip() for s in sites.split(",") if s.strip()) + ")"
url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
    {"q": query, "hl": "en-IN", "gl": "IN", "ceid": "IN:en"})
request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(request, timeout=15) as response:
    items = ET.fromstring(response.read()).findall(".//item")[:10]
print(f"\n--- {len(items)} results ---")
for n, item in enumerate(items, 1):
    print(f"{n}. {item.findtext('title')}\n   {item.findtext('pubDate')}\n   {item.findtext('link')}\n")
