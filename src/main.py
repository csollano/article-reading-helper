
from feeds.feed_registry import FEEDS
from feeds.rss_reader import get_articles


def main():
    MAX_DISPLAY = 100 # Maximum number of articles to display. This is a simple way to limit the output for testing purposes. 

    articles = get_articles() # Get articles from the list of RSS feeds defined in feed_registry.py.

    print(f"Total articles collected: {len(articles)}")
    print(f"Showing first {MAX_DISPLAY}")

    for article in articles[:MAX_DISPLAY]:
        # For loop to print using dictionary keys to access article information. This is a simple way to display the articles in the console for testing purposes.
        print(f"Title: {article['title']}") 
        print(f"Link: {article['link']}")
        print(f"Source: {article['source']}")

        print("-" * 50) # Print a separator line between articles for better readability.

# Run the main function when the script is executed directly - This means that if this script is imported as a module in another script, the main() function will not be executed automatically. 
# This allows for better reusability of the code.
if __name__ == "__main__":
    main()