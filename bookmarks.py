import json
import os

BOOKMARKS_FILE = "bookmarks.json"


def load_bookmarks():
    """Load saved bookmarks from the JSON file."""
    if not os.path.exists(BOOKMARKS_FILE):
        return []  # No bookmarks yet, return empty list
    
    with open(BOOKMARKS_FILE, "r") as f:
        return json.load(f)


def save_bookmark(article):
    """
    Save a single article to bookmarks.
    
    - article: a dict with title, url, description, etc.
    """
    bookmarks = load_bookmarks()

    # Avoid saving duplicates (check by URL)
    urls = [b["url"] for b in bookmarks]
    if article["url"] in urls:
        return False  # Already saved

    # Save only the fields we care about
    bookmark = {
        "title": article.get("title", "No title"),
        "url": article.get("url", ""),
        "description": article.get("description", "No description"),
        "source": article.get("source", {}).get("name", "Unknown"),
    }

    bookmarks.append(bookmark)

    with open(BOOKMARKS_FILE, "w") as f:
        json.dump(bookmarks, f, indent=2)

    return True  # Successfully saved


def delete_bookmark(index):
    """Delete a bookmark by its index in the list."""
    bookmarks = load_bookmarks()

    if index < 0 or index >= len(bookmarks):
        return False  # Invalid index

    bookmarks.pop(index)

    with open(BOOKMARKS_FILE, "w") as f:
        json.dump(bookmarks, f, indent=2)

    return True
