from flask import Flask, render_template

from src.feeds.rss_reader import get_articles
from src.selection.random_selector import choose_random_article
app = Flask(__name__)


@app.route("/")
def home():

    articles = get_articles()

    article = choose_random_article(articles)

    return render_template(
        "index.html",
        article=article
    )

if __name__ == "__main__":
    app.run(debug=True)
