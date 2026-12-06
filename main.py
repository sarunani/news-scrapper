
import json

from scraper import NewsScraper


def main():
    website_url = "https://www.bbc.com/news"

    scraper = NewsScraper(website_url)

    print("Starting news scraper...")

    news = scraper.scrape_news()

    if not news:
        print("No news articles found.")
        return

    print(f"\nFound {len(news)} news articles:\n")

    for index, article in enumerate(news, start=1):
        print(f"{index}. {article['title']}")
        print(f"Description: {article['description']}")
        print(f"Link: {article['link']}")
        print("-" * 60)

    # Save news to JSON file
    with open("news.json", "w", encoding="utf-8") as file:
        json.dump(
            news,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nNews successfully saved to news.json")


if __name__ == "__main__":
    main()
