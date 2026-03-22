# services/library_service.py
from models.book import Book

class LibraryService:
    def __init__(self, repo):
        self.repo = repo

    def add_book(self, title, author, year):
        books = self.repo.get_all()
        new_id = max([b.id for b in books], default=0) + 1
        book = Book(id=new_id, title=title, author=author, year=year)
        books.append(book)
        self.repo.save(books)
        return book

    def delete_book(self, book_id):
        self.repo.delete(book_id)

    def get_all_books(self):
        return self.repo.get_all()

    def search_books(self, query):
        query_lower = query.lower()
        return [b for b in self.repo.get_all() if query_lower in b.title.lower() or query_lower in b.author.lower()]

    def mark_book(self, book_id, is_read):
        books = self.repo.get_all()
        for b in books:
            if b.id == book_id:
                b.is_read = is_read
        self.repo.save(books)

    def get_stats(self):
        books = self.repo.get_all()
        total = len(books)
        read = len([b for b in books if b.is_read])
        if books:
            authors = {}
            for b in books:
                authors[b.author] = authors.get(b.author, 0) + 1
            top_author = max(authors, key=authors.get)
        else:
            top_author = None
        return total, read, top_author