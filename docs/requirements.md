# Requirements and architecture

## Functional requirements

1. Add a book with a non-empty title and author and a unique numeric ID.
2. List books and their availability.
3. Search titles and authors without case sensitivity.
4. Borrow only an available book and return only a borrowed book.
5. Persist changes between sessions.

## Non-functional goals

Keep the interface understandable, use only Python's standard library and provide clear feedback for invalid input.

## Architecture

The command-line menu calls methods on a Library object. The object manages a list of book dictionaries and persists it to a JSON file. Each record contains an ID, title, author and availability flag. Tests use temporary files to avoid changing actual library records.
