# Devlog
This document combines a changelog and key learnings from the development process of the Article Reading Helper.

## 17-6-2026 [Version 0.0]
### Worked On:

Setting up basic folder structure (data, docs, src, tests, gitignore, readme) and deciding upon what documentation would be carried out. 
architecture.md Version 0.1 (Pre-development — design may evolve during implementation) 
roadmap 1.0 (Project goals through V0-V2)

### Learned: 

Types of common markdown documentation in software development projects and their purposes.

### Problems:

Several options presented themselves from research, and it was necessary to decide what would be efficient and actually useful for solo development.
Final decision was to write a project roadmap (roadmap.md), development log (devlog.md) and an architecture overview (architecture.md).

### Solution and Reasoning:

The roadmap aims to mitigate the most significant challenge I encountered in  previous independent projects, which was time inefficiency from arbitrarily switching between feature goals and distraction with elements that should have been saved for later development stages. Writing this pre-development aims to help me focus on incremental features and their success before moving forward, and improve overall efficiency.

This development log combines a changelog and key learnings in one file, as I had previously found it inefficient to maintain both separately. This also follows a more natural flow of thought by explicitly connecting what was done to what was learnt.

The architecture file aims to develop my confidence with articulating system design, as well as quick reference the responsibility of components to check separation of concerns as development is conducted.

### Next Step:

First development session focused on Version 0.1 goals (see roadmap.md). 

## 17-6-2026 [Version 0.1]
### Worked On:

feed_registry.py - Added one RSS source in a python list (The Public Domain Review)
rss_reader.py - Installed and imported feedparser and implemented nested for loops to read RSS and extract title, link and source
main.py - Wired the above files together in main for version 0.1 success criteria testing via printing to terminal.

Conducted success criteria testing, updated documentation to reflect 0.1 after confirmation.

### Learned:

How to use feedparser, common RSS elements

### Problems:

Unsure how to read title of a publication as opposed to a title of an article.

### Solution and Reasoning:

Used feed.feed.get() to get publication title, as feed.feed contains metadata about the website or RSS channel itself as opposed to entry

### Next Step:

Second development session focused on Version 0.2 goals (see roadmap.md). 
Likely problem to resolve will be the size of the list (too large to be convienent for testing). This comes from the observation that one source was fairly large to print in this session (Version 0.1).


## 17-6-2026 [Version 0.2]
### Worked On:

feed_registry.py - Added two more RSS sources into the python list (Aeon, HackerNews)
rss_reader.py - Added a request header and commenting noting runtime complexity.
main.py - Implemented functionality for setting a maximum number of articles displayed in terminal to aid testing, and relevant print statements for clarity.

Resolved a bug in trying to integrate Noema (more details under Problems/Solution)

Conducted success criteria testing, updated documentation to reflect 0.2 (Articles can be collected from at least three sources) after confirmation in terminal.

### Learned:

How websites differ on RSS availability (Some publications provide public RSS feeds that can be consumed directly, while others do not expose RSS feeds or restrict access) and what request headers are relevant to this application type.

### Problems:

One intended source (Noema) did not provide an easily accessible RSS feed for this project, preventing article retrieval. This caused a bug during testing where these did not display in terminal.

### Solution and Reasoning:

In feed_registry.py, I replaced Noema with alternative sources (HackerNews, Aeon) which provided publicly accessible RSS feeds and non-paywalled articles (manually checked by accessing the sites), so development could continue without changing the project's architecture. 

### Next Step:

Third development session focused on Version 0.3 goals (see roadmap.md). 

Future problem to resolve will be cleaning data to avoid non-article results, such as advertising by the site for donation or buying site merchandise. This became apparent during this development session. At this stage I will stick to the roadmap, and will consider this after basic database functionality is complete.


## 17-6-2026 [Version 0.3]

### Worked On:

random_selector.py - Implemented logic for selecting a random article using Python's random module.
main.py - Added functionality to display the randomly chosen article and removed previous testing print statements.

### Learned:

Previous familiarity with the random module made this fairly straightforward, some refreshing on syntax was done.

### Problems:

N/A. Increment was small enough no issues were encountered.


### Next Step:
Fourth development session focused on Version 0.4 goals (see roadmap.md), importantly includes SQLite. 

## 17-6-2026 [Version 0.4]

### Worked On:

schema.py
storage.py

### Learned:

instability of rss

### Problems:

related to learning. turned out not to be a huge problem for project goal (could go back and figure out which source caused it, but seemed unnecessary as functionality still intact)

### Next Step:


## 17-6-2026 [Version 1.0]


### Worked On:

email_sender.py
main.py

### Learned:

os, dotenv, refamiliarisation with smtplib, email.message

### Problems:


### Next Step:

## 17-6-2026 [Version 2.0]

### Worked On:

all files inside the web subfolder -

### Learned:

working with terminal i.e. why py -m flask --app web.app run works > vscode
use of __init__.py 

### Problems:

configuring root of project so src could be used as backend

### Solution and Reasoning

### Next Step:

## 17-6-2026 [Version 2.1]


### Worked On:

index.html
style.css

### Learned:

eyebrow. codex assistant for styling again. explain why. cite prompt.

### Problems:


### Next Step:



## 18-6-2026 [Version 2.2]


### Worked On:


### Learned:


### Problems:


### Next Step: