
from feeds.feed_registry import FEEDS
from feeds.rss_reader import get_articles
from selection.random_selector import choose_random_article


def main():
    articles = get_articles() # Get articles from the list of RSS feeds defined in feed_registry.py.
    selected_article = choose_random_article(articles)

    print(f"Total articles collected: {len(articles)}")

    if selected_article is None:
        print("No articles available to choose from.")
        return

    print("Today's article:")
    print(f"Title: {selected_article['title']}")
    print(f"Link: {selected_article['link']}")
    print(f"Source: {selected_article['source']}")

# Run the main function when the script is executed directly - This means that if this script is imported as a module in another script, the main() function will not be executed automatically. 
# This allows for better reusability of the code.
if __name__ == "__main__":
    main()
