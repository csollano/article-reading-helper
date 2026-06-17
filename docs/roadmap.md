# Roadmap

## Vision

Create a system that delivers one interesting article per day from curated sources.

---

# Version 0.1

Goal:
Prove that articles can be collected.

Features:

* [x] Read a single RSS feed
* [x] Display article titles (also displays source and link)
* [x] Basic project structure

Success Criteria:

* Program successfully retrieves articles from one source.
[x] Tested with The Public Domain Review

As of 17.6.26, prints to terminal successfully.

---

# Version 0.2

Goal:
Aggregate multiple sources.

Features:

* [x] Multiple RSS feeds
* [x] Unify to a single article list

Success Criteria:

* Articles can be collected from at least three sources.
[x] Tested with Aeon, Public Domain Review and Hacker News. Prints to terminal.

---

# Version 0.3

Goal:
Select a daily article.

Features:

* [ ] Random article selection
* [ ] Terminal output

Success Criteria:

* Program chooses one article from the available pool.

---

# Version 0.4

Goal:
Prevent duplicates.

Features:

* [ ] SQLite database
* [ ] Tracking of articles already sent

Success Criteria:

* Previously selected articles are not chosen again.

---

# Version 1.0

Goal:
Daily usable product.

Features:

* [ ] Email delivery
* [ ] Automated scheduling

Success Criteria:

* User receives one article each day.

---

# Version 2.0

Goal:
Introduce web interface.

Features:

* [ ] Flask application
* [ ] Today's article page

Success Criteria:

* User see selection through a website.

---

# Version 2.1

Goal:
Introduce web interactivity.

Features:

* [ ] Add UI


Success Criteria:

* User can interact with the front-end to trigger selection.

---

# Future Ideas

* AI summaries
* Tag filtering
* Reading streaks
* Mobile app
* React frontend
