# Memo CLI 📝

## Overview
**Memo CLI** is a lightweight, context-aware note-taking tool for the terminal. It's designed for developers, system administrators, and anyone who lives in the command line and needs to jot down quick thoughts, snippets, or context without breaking their flow.

The problem it solves is the friction of context-switching between a terminal workspace and a separate note-taking application.

## Key Features
- **Fast Entry:** `memo add "message"` adds a timestamped note instantly.
- **Categorization:** Use tags to group related notes (e.g., `--tag projectX`).
- **Quick Retrieval:** List recent notes or search for specific keywords.
- **Zero Configuration:** Works out of the box with personal local storage.

## Installation & Usage

### 1. Requirements
- Python 3.8+ (no external dependencies)

### 2. Basic Commands
```bash
# Add a memo
python3 memo.py add "Fix the Docker issue" --tag work

# List last 10 memos
python3 memo.py list

# Search for a keyword
python3 memo.py search "Docker"
```

## Value Proposition
Most note-taking apps (Obsidian, Notion, etc.) are powerful but heavy. **Memo CLI** occupies the space of a "digital scratchpad"—ephemeral enough for quick thoughts, but persistent enough to be searched and referenced later. 

## Project Highlights
- **Architecture:** Local-first, persistence-based on human-readable JSON.
- **Simplicity:** Zero-dependencies using Python's `argparse` and `json` standard libraries.
- **Minimalist:** Focuses on one thing (quick capture) and does it well.
