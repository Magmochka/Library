from repositories.book_repository import JsonBookRepository
from services.library_service import LibraryService
from presentation.cli import CLI

def main():
    repo = JsonBookRepository("data/books.json")
    service = LibraryService(repo)
    cli = CLI(service)
    cli.run()

if __name__ == "__main__":
    main()