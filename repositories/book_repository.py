import json
from models.book import Book
from abc import ABC, abstractmethod

class BaseBookRepository(ABC):
    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, book_id):
        pass

    @abstractmethod
    def save(self, books):
        pass

    @abstractmethod
    def delete(self, book_id):
        pass

class JsonBookRepository(BaseBookRepository):
    def __init__(self, file_path):
        self.file_path = file_path

    def _read_file(self):
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def _write_file(self, data):
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def get_all(self):
        data = self._read_file()
        return [Book(**item) for item in data]

    def get_by_id(self, book_id):
        books = self.get_all()
        for b in books:
            if b.id == book_id:
                return b
        return None

    def save(self, books):
        data = [b.__dict__ for b in books]
        self._write_file(data)

    def delete(self, book_id):
        books = self.get_all()
        books = [b for b in books if b.id != book_id]
        self.save(books)