# AGENTS.md - Instructions for Future Developers

## Project Overview

**Bookkeeper** is a command-line tool for recording books you've read and storing notes, quotes, and insights. It uses Python with JSON file storage (no database).

## Project Structure

```
bookkeeper/
├── src/
│   ├── bookkeeper.py      # Core data management functions
│   ├── cli.py             # Command-line interface
│   └── data.json          # JSON file storing books and notes
├── tests/
│   └── test_bookkeeper.py # 7 unit tests
├── .github/
│   └── workflows/
│       └── tests.yml      # GitHub Actions CI/CD
├── bookkeeper.py          # Main entry point script
├── README.md              # User documentation
└── AGENTS.md              # This file
```

## Setup Instructions

1. Clone the repository
2. Create virtual environment: `python3 -m venv venv`
3. Activate: `source venv/bin/activate`
4. Install dependencies: `pip install pytest`

## How to Run

**Run the tool:**
```bash
python bookkeeper.py add-book "Title" "Author"
python bookkeeper.py list-books
python bookkeeper.py add-note "Title" "Note text"
python bookkeeper.py show "Title"
```

**Run tests:**
```bash
python -m pytest tests/ -v
```

## Code Overview

### `src/bookkeeper.py`
- `load_books()`: Loads books from JSON file
- `save_books(books)`: Saves books to JSON file
- `add_book(title, author)`: Adds a new book
- `add_note(title, note)`: Adds a note to a book
- `list_books()`: Returns alphabetically sorted list of books
- `show_book(title)`: Shows book details with all notes

### `src/cli.py`
- `main()`: Parses command-line arguments and routes to bookkeeper functions

### `tests/test_bookkeeper.py`
- 7 tests covering normal operation, edge cases, and error handling

## Important Rules

**DO NOT CHANGE:**
- The JSON file format in `src/data.json` (books stored with title, author, date_read, notes)
- Function signatures in `src/bookkeeper.py`
- The four commands: `add-book`, `add-note`, `list-books`, `show`
- Alphabetical sorting of books by title in `list_books()`

**YOU CAN MODIFY:**
- Error messages and user-facing text
- Internal implementation details
- Add new features (while keeping existing ones working)
- Improve test coverage

## Testing

All 7 tests must pass:
```bash
python -m pytest tests/ -v
```

GitHub Actions automatically runs tests on every push to main.

## Git Workflow

```bash
git add <files>
git commit -m "Description of changes"
git push origin main
```

Commits are automatically tested via GitHub Actions.