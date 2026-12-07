# Bookkeeper

A simple command-line tool for recording books you've read and storing notes, quotes, and insights from each book.

## Installation

1. Clone this repository:
```bash
git clone https://github.com/owenjmatthews/bookkeeper.git
cd bookkeeper
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install pytest
```

## Usage

Run the tool using:
```bash
python bookkeeper.py <command> [arguments]
```

### Commands

**Add a book:**
```bash
python bookkeeper.py add-book "Book Title" "Author Name"
```

**List all books (alphabetically):**
```bash
python bookkeeper.py list-books
```

**Add a note to a book:**
```bash
python bookkeeper.py add-note "Book Title" "Your note or quote"
```

**Show details about a book:**
```bash
python bookkeeper.py show "Book Title"
```

## Example Usage

```bash
# Add books
python bookkeeper.py add-book "Atomic Habits" "James Clear"
python bookkeeper.py add-book "Deep Work" "Cal Newport"

# List all books
python bookkeeper.py list-books

# Add notes
python bookkeeper.py add-note "Atomic Habits" "Start with 2-minute rule"
python bookkeeper.py add-note "Atomic Habits" "Small changes compound over time"

# View a specific book
python bookkeeper.py show "Atomic Habits"
```

## Testing

Run the test suite:
```bash
python -m pytest tests/ -v
```

## Data Storage

Books and notes are stored in `src/data.json` as a simple JSON file.