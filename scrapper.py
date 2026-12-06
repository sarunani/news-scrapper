
import requests
from bs4 import BeautifulSoup


class NewsScraper:

    def __init__(self, url):
        self.url = url
        self.headers = {
            "User-Agent": "Mozilla/5.0"
        }

    def fetch_page(self):
        """Fetch website HTML."""
        try:
            response = requests.get(
                self.url,
                headers=self.headers,
                timeout=15
            )
            response.raise_for_status()
            return response.text

        except requests.RequestException as error:
            print(f"Error fetching website: {error}")
            return None

    def scrape_news(self):
        """Extract news headlines and links."""
        html = self.fetch_page()

        if not html:
            return []

        soup = BeautifulSoup(html, "html.parser")
        news_list = []

        # Find article elements
        articles = soup.find_all("article")

        for article in articles:
            headline = article.find(["h1", "h2", "h3"])

            if not headline:
                continue

            link_tag = headline.find("a") or article.find("a")

            if not link_tag:
                continue

            title = headline.get_text(strip=True)
            link = link_tag.get("href", "")

            description_tag = article.find("p")
            description = (
                description_tag.get_text(strip=True)
                if description_tag else ""
            )

            if link.startswith("/"):
                from urllib.parse import urljoin
                link = urljoin(self.url, link)

            news_list.append({
                "title": title,
                "description": description,
                "link": link
            })

        return news_list
