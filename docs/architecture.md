# Architecture — Article Reading Helper

## 1. System Overview

The Article Reading Helper application:

1. Collects articles from RSS feeds
2. Stores and tracks articles locally
3. Selects one article per run (initially random, later with checks to avoid duplication)
4. Optionally delivers the article (email / web later)

Each folder is designed to handle one concern.

---

## 2. High-Level Data Flow

### Daily Pipeline (Version 1)

```
RSS Feeds
   ↓
Feed Collector (rss_reader.py)
   ↓
List of Articles (in memory)
   ↓
Selection Engine (random_selector.py)
   ↓
Chosen Article
   ↓
Storage (SQLite via storage.py)
   ↓
Delivery (email_sender.py OR terminal output)
```

---

## 3. Project Structure (File-Level Architecture)

```
daily-reader/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── docs/
│   ├── roadmap.md
│   ├── architecture.md
│   ├── decisions.md
│   ├── backlog.md
│   └── devlog.md
│
├── data/
│   └── reader.db              # SQLite database (created later)
│
├── src/
│   ├── main.py                # Orchestrates the system (entry point)
│   │
│   ├── feeds/
│   │   ├── rss_reader.py      # Fetches and parses RSS feeds
│   │   └── feed_registry.py   # Stores list of RSS URLs
│   │
│   ├── selection/
│   │   └── random_selector.py # Chooses one article from a list
│   │
│   ├── database/
│   │   ├── storage.py         # Reads/writes SQLite database
│   │   └── schema.py          # Defines database structure
│   │
│   ├── delivery/
│   │   └── email_sender.py    # Sends selected article via email
│   │
│   └── web/
│       └── app.py             # Flask app (later stage)
│
└── tests/
    └── (future unit tests)
```

---

## 4. Component Responsibilities

## 4.1 main.py (Orchestrator)

**Role:** Entry point of the system.

Responsibilities:

* Calls feed reader
* Passes articles to selector
* Sends selected article to storage
* Triggers delivery (email or print)

Important principle:

> main.py does NOT implement logic — it coordinates modules.

---

## 4.2 feeds/

### feed_registry.py

**Purpose:** Defines *what sources exist*

Example responsibility:

* List of RSS feed URLs

Why it exists:

* Keeps sources separate from logic
* Makes adding/removing feeds trivial


---

### rss_reader.py

**Purpose:** Fetch and parse RSS feeds

Responsibilities:

* Request RSS XML from URLs
* Parse feed data
* Convert into Python objects

Output format:

```
{
  "title": "...",
  "link": "...",
  "source": "..."
}
```

Why separate:

* RSS parsing is a self-contained concern
* Can be replaced later (API, scraping, etc.)

### Uses:
#### feedparser
feedparser is a Python library that reads RSS feeds and turns them into usable Python objects.
As RSS feeds are usually in XML, feedparser is used to convert RSS into Python dictionaries for easier manipulation.

---

## 4.3 selection/

### random_selector.py

**Purpose:** Decide which article is chosen

Responsibilities:

* Accept list of articles
* Apply selection logic (initially random)
* Return one article

Future upgrades:

* Weighted selection
* Topic-based filtering
* “Unread-first” logic

Why separate:

* Selection strategy may change frequently
* Should not affect RSS or database code

---

## 4.4 database/

### schema.py

**Purpose:** Defines structure of stored data

Planned tables:

**articles**

* id
* title
* url
* source
* date_selected

Why separate:

* Schema changes independently from logic

---

### storage.py

**Purpose:** Interface to SQLite database

Responsibilities:

* Create database if not exists
* Insert article
* Check duplicates
* Query history

Key idea:

> No SQL should appear outside this file.

Why separate:

* Centralises all database logic
* Prevents SQL scattered across project

---

## 4.5 delivery/

### email_sender.py

**Purpose:** Deliver selected article to user

Responsibilities:

* Format email subject/body
* Send email (SMTP or API)
* Handle delivery errors

Input:

* Single article object

Why separate:

* Delivery method may change (email → Discord → web)
* Keeps system flexible

---

## 4.6 web/ (Future Phase)

### app.py (Flask)

**Purpose:** Web interface to system

Responsibilities:

* Display latest article
* Show reading history
* Allow source management (future)

Data source:

* SQLite database via storage.py

Why separate:

* Web layer is just a “view”
* Should not contain core logic

---

## 5. data/ Folder Purpose

The `data/` folder stores **runtime-generated information**, not code.

Examples:

* SQLite database (`reader.db`)
* Cached articles (future)
* User settings (future JSON files)

Why it exists:

* Keeps generated data separate from source code
* Makes backup, reset, and deployment easier

Important rule:

> Code lives in `src/`, data lives in `data/`.

---

## 6. Dependency Direction Rules

To keep the system clean:

### Allowed dependencies:

* main.py → all modules
* selection → (no dependencies on delivery or web)
* feeds → (no dependencies on database or delivery)
* database → independent
* delivery → depends only on article structure

### Forbidden dependencies:

* feeds → database
* selection → RSS
* delivery → feeds
* web → RSS directly

Why:

> Prevents tightly coupled code that is hard to change

---

## 7. Design Philosophy

This project follows:

### 1. Separation of Concerns

Each file does one job.

### 2. Replaceability

Any module can be replaced without rewriting the system.

### 3. Incremental Complexity

Start simple:

* RSS → random → print

Then evolve:

* storage → email → web

### 4. Data vs Code Separation

* `src/` = logic
* `data/` = information generated by logic

---

## 8. Future Extensions

Planned architecture additions:

* React frontend (replaces Flask templates, not backend)
* AI-based selection engine
* Tag-based filtering system
* Multi-delivery system (email, Discord, mobile)

---
