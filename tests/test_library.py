import tempfile
import unittest
from pathlib import Path
from library import Library

class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'books.json'
        self.library = Library(self.path)

    def test_add_and_search(self):
        book = self.library.add('Emma', 'Jane Austen')
        self.assertEqual(self.library.search('austen'), [book])
        self.assertEqual(self.library.search('missing'), [])

    def test_borrow_and_return(self):
        book = self.library.add('Emma', 'Jane Austen')
        self.assertTrue(self.library.borrow(book['id']))
        self.assertFalse(self.library.borrow(book['id']))
        self.assertTrue(self.library.return_book(book['id']))
        self.assertFalse(self.library.return_book(book['id']))

    def test_persistence(self):
        self.library.add('Emma', 'Jane Austen')
        self.library.borrow(1)
        self.assertFalse(Library(self.path).books[0]['available'])

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            self.library.add('', 'Author')
        self.assertFalse(self.library.borrow(999))

if __name__ == '__main__':
    unittest.main()
