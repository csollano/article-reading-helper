
from feeds.feed_registry import FEEDS
from feeds.rss_reader import get_articles

def main():
    articles = get_articles() # Get articles from the list of RSS feeds defined in feed_registry.py.
    # For loop to print using dictionary keys to access article information. This is a simple way to display the articles in the console for testing purposes.
    for article in articles:
        print(f"Title: {article['title']}") 
        print(f"Link: {article['link']}")
        print(f"Source: {article['source']}")

        print("-" * 50) # Print a separator line between articles for better readability.

# Run the main function when the script is executed directly - This means that if this script is imported as a module in another script, the main() function will not be executed automatically. 
# This allows for better reusability of the code.
if __name__ == "__main__":
    main()