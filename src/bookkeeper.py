import json
import os
from datetime import date

DATA_FILE = "src/data.json"

def load_books():
    import os
    if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
        return {}
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_books(books):
    """Save books to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(books, f, indent=2)

def add_book(title, author):
    """Add a new book."""
    books = load_books()
    if title in books:
        return f"Book '{title}' already exists!"
    books[title] = {
        "author": author,
        "date_read": str(date.today()),
        "notes": []
    }
    save_books(books)
    return f"Added book: {title}"

def add_note(title, note):
    """Add a note to a book."""
    books = load_books()
    if title not in books:
        return f"Book '{title}' not found!"
    books[title]["notes"].append(note)
    save_books(books)
    return f"Added note to {title}"

def list_books():
    """List all books in alphabetical order."""
    books = load_books()
    if not books:
        return "No books yet!"
    sorted_titles = sorted(books.keys())
    result = "Books:\n"
    for i, title in enumerate(sorted_titles, 1):
        author = books[title]["author"]
        result += f"{i}. {title} - {author}\n"
    return result

def show_book(title):
    """Show a book and all its notes."""
    books = load_books()
    if title not in books:
        return f"Book '{title}' not found!"
    book = books[title]
    result = f"Title: {title}\n"
    result += f"Author: {book['author']}\n"
    result += f"Date Read: {book['date_read']}\n"
    result += "Notes:\n"
    if book["notes"]:
        for note in book["notes"]:
            result += f"- {note}\n"
    else:
        result += "- No notes yet\n"
    return result