"""Introductory library management system."""
import json
from pathlib import Path

class Library:
    def __init__(self, path='books.json'):
        self.path = Path(path)
        self.books = json.loads(self.path.read_text()) if self.path.exists() else []

    def save(self):
        self.path.write_text(json.dumps(self.books, indent=2), encoding='utf-8')

    def add(self, title, author):
        if not title.strip() or not author.strip():
            raise ValueError('Title and author are required.')
        book = {'id': max((b['id'] for b in self.books), default=0)+1,
                'title': title.strip(), 'author': author.strip(), 'available': True}
        self.books.append(book)
        self.save()
        return book

    def search(self, query):
        return [b for b in self.books if query.casefold() in (b['title']+' '+b['author']).casefold()]

    def change_status(self, book_id, available):
        for book in self.books:
            if book['id'] == book_id:
                if book['available'] == available:
                    return False
                book['available'] = available
                self.save()
                return True
        return False

    def borrow(self, book_id):
        return self.change_status(book_id, False)

    def return_book(self, book_id):
        return self.change_status(book_id, True)


def display(books):
    if not books:
        print('No books found.')
    for b in books:
        status = 'Available' if b['available'] else 'Borrowed'
        print(f"{b['id']}: {b['title']} — {b['author']} [{status}]")


def main():
    library = Library()
    while True:
        print('\nLIBRARY MANAGEMENT SYSTEM\n1. Add book\n2. List books\n3. Search\n4. Borrow\n5. Return\n0. Exit')
        choice = input('Choose an option: ').strip()
        try:
            if choice == '0':
                break
            elif choice == '1':
                library.add(input('Title: '), input('Author: '))
                print('Book added.')
            elif choice == '2':
                display(library.books)
            elif choice == '3':
                display(library.search(input('Title or author: ')))
            elif choice in ('4', '5'):
                book_id = int(input('Book ID: '))
                success = library.borrow(book_id) if choice == '4' else library.return_book(book_id)
                print('Status updated.' if success else 'Book not found or already in requested state.')
            else:
                print('Invalid option.')
        except ValueError as error:
            print('Invalid input:', error)

if __name__ == '__main__':
    main()
