import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from bookkeeper import add_book, add_note, list_books, show_book, load_books
import json

def test_add_book():
    """Test adding a book."""
    result = add_book("Test Book", "Test Author")
    assert "Added book" in result
    books = load_books()
    assert "Test Book" in books
    assert books["Test Book"]["author"] == "Test Author"

def test_add_duplicate_book():
    """Test that duplicate books are not allowed."""
    add_book("Unique Book", "Author")
    result = add_book("Unique Book", "Another Author")
    assert "already exists" in result

def test_add_note():
    """Test adding a note to a book."""
    add_book("My Book", "Author")
    result = add_note("My Book", "Great insight")
    assert "Added note" in result
    books = load_books()
    assert "Great insight" in books["My Book"]["notes"]

def test_add_note_nonexistent_book():
    """Test adding a note to a book that doesn't exist."""
    result = add_note("Nonexistent Book", "Some note")
    assert "not found" in result

def test_list_books_alphabetical():
    """Test that books are listed alphabetically."""
    add_book("Zebra", "Author Z")
    add_book("Apple", "Author A")
    add_book("Banana", "Author B")
    result = list_books()
    # Check that Apple comes before Banana comes before Zebra
    apple_pos = result.find("Apple")
    banana_pos = result.find("Banana")
    zebra_pos = result.find("Zebra")
    assert apple_pos < banana_pos < zebra_pos

def test_show_book_with_notes():
    """Test showing a book with notes."""
    add_book("Book with Notes", "Author")
    add_note("Book with Notes", "Note 1")
    add_note("Book with Notes", "Note 2")
    result = show_book("Book with Notes")
    assert "Book with Notes" in result
    assert "Note 1" in result
    assert "Note 2" in result

def test_show_nonexistent_book():
    """Test showing a book that doesn't exist."""
    result = show_book("Does Not Exist")
    assert "not found" in result