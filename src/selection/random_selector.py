import random

# This module contains the logic for selecting a random article from a list of articles.

def choose_random_article(articles):
    """Choose one article from a list of articles."""
    if not articles:
        return None

    return random.choice(articles)
