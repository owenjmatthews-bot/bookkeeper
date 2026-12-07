import sys
from bookkeeper import add_book, add_note, list_books, show_book

def main():
    if len(sys.argv) < 2:
        print("Usage: python src/cli.py <command> [args]")
        print("Commands:")
        print("  add-book <title> <author>")
        print("  add-note <title> <note>")
        print("  list-books")
        print("  show <title>")
        return

    command = sys.argv[1]

    if command == "add-book":
        if len(sys.argv) < 4:
            print("Usage: add-book <title> <author>")
            return
        title = sys.argv[2]
        author = sys.argv[3]
        print(add_book(title, author))

    elif command == "add-note":
        if len(sys.argv) < 4:
            print("Usage: add-note <title> <note>")
            return
        title = sys.argv[2]
        note = " ".join(sys.argv[3:])
        print(add_note(title, note))

    elif command == "list-books":
        print(list_books())

    elif command == "show":
        if len(sys.argv) < 3:
            print("Usage: show <title>")
            return
        title = sys.argv[2]
        print(show_book(title))

    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()