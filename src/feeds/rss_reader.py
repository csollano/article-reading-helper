# Python module to return articles from a list of RSS feeds.
# Uses the feedparser library to parse RSS feeds and extract article information.
import feedparser
from .feed_registry import FEEDS

# Function to get articles from the list of RSS feeds defined in feed_registry.py.  

# RUNTIME COMPLEXITY: O(n*m) where n is the number of feeds and m is the average number of articles per feed.

# This is because we need to loop through each feed and then loop through each article in the feed to extract information.

def get_articles():

    articles = [] # List to store article information extracted from RSS feeds.

    for feed_url in FEEDS: # Loop through each feed URL in the FEEDS list and parse the feed to extract article information.

        feed = feedparser.parse(
            feed_url,
            request_headers={
                "User-Agent": "ArticleChoiceHelperStudentProject/0.2 (educational use)" # Sets a custom User-Agent header to identify the application when making requests to the RSS feeds, good practice to avoid being blocked by servers that may restrict access from unknown/default user agents and good etiquette.
            }
        ) # Parse the RSS feed using feedparser. This will return a feed object that contains information about the feed and its entries (articles).

        if feed.bozo:
            continue 
        # If there was an error parsing the feed (indicated by the bozo flag), skip to the next feed URL.

        # Loop through each entry (article) in the feed and extract title, link, and source. Store this information in a dictionary and append it to the articles list.
        # Uses the get method to safely extract information from the feed entries, providing default values if certain fields are missing. At this stage this is sufficient.
        for entry in feed.entries:

            article = {
                "title": entry.get("title", "No Title"), # Extract the title of the article, or use "No Title" if the title is not available.
                "link": entry.get("link", ""), # Extract the link to the article, or use an empty string if the link is not available.
                "source": feed.feed.get("title", "Unknown Source") # Extract the title of the feed as the source of the article, or use "Unknown Source" if the feed title is not available.
            }
            articles.append(article) # Append the article dictionary to the articles list.

    return articles


