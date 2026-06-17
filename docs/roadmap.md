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

* [x] Random article selection
* [x] Terminal output

Success Criteria:

* Program chooses one article from the available pool.
[x] Outputs in following format to terminal:
Today's article:
Title: Stop Killing Games fails to secure EU law despite 1.3M signatures
Link: https://www.dexerto.com/gaming/stop-killing-games-fails-to-secure-eu-law-despite-1-3m-signatures-3376431/
Source: Hacker News

---

# Version 0.4

Goal:
Prevent duplicates.

Features:

* [x] SQLite database
* [x] Tracking of articles already sent

Success Criteria:

* Previously selected articles are not chosen again.
[x] Prints to terminal tracking indicator in following format:
Total articles collected: 180
Articles not selected before: 179
---

# Version 1.0

Goal:
Usable product.

Features:

* [x] Email delivery
* [ ] Automated scheduling

Success Criteria:

* User receives one article, email can be sent with relevant information.
[x] Tested through terminal, sent from personal email to itself. Sends source, link and title as well as 'Your Daily Reading' subject.

-Automated scheduling decided to make a later feature as it is not strictly necessary.

---

# Version 2.0

Goal:
Introduce web interface.

Features:

* [x] Flask application
* [ ] Today's article page

Success Criteria:

* User see selection through a website.

---

# Version 2.1

Goal:
Introduce web interactivity.

Features:

* [x] Add UI


Success Criteria:

* User can interact with the front-end to trigger selection.

---

# Version 2.2 (New)
Goal:
Introduce triggering email code Flask route and corresponding UI.

Features:

* []

Success Criteria:

* Clicking UI button triggers email to be sent.


# Future Ideas

* AI summaries
* Tag filtering
* Reading streaks
* Mobile app
* React frontend
* Calendar scheduling for email
