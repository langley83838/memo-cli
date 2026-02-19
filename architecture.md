# Memo CLI Design Documentation 🛠️

## Project Overview
**Memo CLI** is a minimalist, single-user note-taking system designed for terminal workflows. The primary goal is to provide a "digital scratchpad" with minimal overhead.

## Architecture & Design Choices

### 1. Persistence Model: Local JSON Storage
The system stores all data in a single JSON file (`~/.memo.json`). 

- **Why JSON?**
    - Human-readable (allows inspection without use of the tool).
    - Lightweight parsing using the Python standard library.
    - Zero dependencies required for the end user.
- **Why Local-First?**
    - Ensures lightning-fast write operations.
    - Works offline.
    - Simplifies privacy and data ownership (data never leaves the user's machine).

### 2. Command Line Framework: `argparse`
The CLI uses the Python `argparse` standard library. 

- **Sub-commands:** Organizes functionality into `add`, `list`, and `search`.
- **Typing Support:** Future versions could leverage `pydantic` or `Typer`, but for this minimalist implementation, we prioritize zero-dependency setup.

### 3. Data Schema
A single memo is represented as a dictionary:

```json
{
    "timestamp": "2026-02-19T07:19:08.123456+00:00",
    "content": "Message content here",
    "tag": "general"
}
```

### 4. Workflow Strategy
The design focuses on a "Capture First, Refine Later" philosophy. The `add` command is optimized for speed, needing only a single argument to work successfully.

## Future Roadmap (Potential Enhancements)
- **TUI (Terminal User Interface):** Implement a simple list view using `curses`.
- **Exporter:** Add functionality to export memos as a Markdown file for integration with Obsidian.
- **Encryption:** Optional local encryption for sensitive notes.

## Error Handling
- The application provides basic error messages if the data file is inaccessible or corrupted.
- It uses standard error (stderr) for error reporting and stdout for normal output.
