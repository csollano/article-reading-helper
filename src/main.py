
from feeds.feed_registry import FEEDS
from feeds.rss_reader import get_articles
from database.storage import (
    article_has_been_selected,
    save_selected_article,
    setup_database,
)
from selection.random_selector import choose_random_article
from delivery.email_sender import send_article


def main():
    setup_database()

    articles = get_articles() # Get articles from the list of RSS feeds defined in feed_registry.py.
    unread_articles = []

    for article in articles:
        if not article_has_been_selected(article):
            unread_articles.append(article)

    selected_article = choose_random_article(unread_articles)

    print(f"Total articles collected: {len(articles)}")
    print(f"Articles not selected before: {len(unread_articles)}")

    if selected_article is None:
        print("No new articles available to choose from.")
        return

    save_selected_article(selected_article)

    send_article(selected_article)
    
    print("Today's article:")
    print(f"Title: {selected_article['title']}")
    print(f"Link: {selected_article['link']}")
    print(f"Source: {selected_article['source']}")

# Run the main function when the script is executed directly - This means that if this script is imported as a module in another script, the main() function will not be executed automatically. 
# This allows for better reusability of the code.
if __name__ == "__main__":
    main()
