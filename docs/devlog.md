# Devlog
This document combines a changelog and key learnings from the development process of the Article Reading Helper.

## 17-6-2026 [Version 0.0.0]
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


