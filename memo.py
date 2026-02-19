import argparse
import json
import os
import sys
from datetime import datetime, timezone

# Configuration
MEMO_FILE = os.path.expanduser("~/.memo.json")

def load_memos():
    if not os.path.exists(MEMO_FILE):
        return []
    try:
        with open(MEMO_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print(f"Error: Could not read {MEMO_FILE}. File may be corrupted.", file=sys.stderr)
        return []

def save_memos(memos):
    try:
        with open(MEMO_FILE, "w") as f:
            json.dump(memos, f, indent=4)
    except IOError as e:
        print(f"Error: Could not write to {MEMO_FILE}: {e}", file=sys.stderr)

def add_memo(content, tag=None):
    memos = load_memos()
    memo = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "content": content,
        "tag": tag or "general"
    }
    memos.append(memo)
    save_memos(memos)
    print(f"Added memo: [{memo['tag']}] {content}")

def list_memos(tag=None, limit=10):
    memos = load_memos()
    if tag:
        memos = [m for m in memos if m.get("tag") == tag]
    
    # Sort by timestamp (newest first)
    memos.sort(key=lambda x: x["timestamp"], reverse=True)
    
    for m in memos[:limit]:
        ts = datetime.fromisoformat(m["timestamp"]).strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{ts}] ({m['tag']}) {m['content']}")

def search_memos(query):
    memos = load_memos()
    results = [m for m in memos if query.lower() in m["content"].lower()]
    
    if not results:
        print(f"No memos found matching '{query}'.")
        return

    for m in results:
        ts = datetime.fromisoformat(m["timestamp"]).strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{ts}] ({m['tag']}) {m['content']}")

def main():
    parser = argparse.ArgumentParser(description="Memo CLI: Lightweight context-aware note taking.")
    subparsers = parser.add_subparsers(dest="command", help="Sub-commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new memo")
    add_parser.add_argument("content", help="Content of the memo")
    add_parser.add_argument("--tag", "-t", help="Assign a tag to the memo")

    # List command
    list_parser = subparsers.add_parser("list", help="List recent memos")
    list_parser.add_argument("--tag", "-t", help="Filter by tag")
    list_parser.add_argument("--limit", "-l", type=int, default=10, help="Number of memos to show")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search memos by content")
    search_parser.add_argument("query", help="Text to search for")

    args = parser.parse_args()

    if args.command == "add":
        add_memo(args.content, args.tag)
    elif args.command == "list":
        list_memos(args.tag, args.limit)
    elif args.command == "search":
        search_memos(args.query)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
