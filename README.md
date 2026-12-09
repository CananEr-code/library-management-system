# Library Management System

An introductory software engineering project exploring library workflows and human-centered design.

## Academic context

Inspired by a four-person team project undertaken during Canan Erez's Software Engineering studies at the University of Oxford. The original project integrated design-thinking tools into the design and development of a library management system. Original source materials are unavailable; this repository is a later, AI-assisted portfolio reconstruction, not the original team submission. The original work is credited to the entire team.

## Features

- Add and list books
- Search by title or author (case-insensitive)
- Borrow and return books using unique IDs
- Track availability and save records in a local JSON file

## Getting started

Requires Python 3.8 or later. No third-party packages are needed.

```sh
python library.py
```

Select option 1 to add a book, option 3 to find it, and option 4 to borrow it. Option 5 returns it. Records persist between sessions.

## Design thinking

See [design notes](docs/design-thinking.md) for a proposed user-centered design process and [requirements](docs/requirements.md) for the scope of this reconstruction.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Limitations

This is a single-user command-line educational prototype, not a production library system. It does not implement accounts, due dates, reservations, concurrent access or a database server. No actual user research or usability results are claimed for this reconstruction.
