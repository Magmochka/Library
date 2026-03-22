class CLI:
    def __init__(self, service):
        self.service = service

    def run(self):
        while True:
            print("\n1. Add book")
            print("2. Delete book")
            print("3. Search books")
            print("4. Show all books")
            print("5. Mark read/unread")
            print("6. Show stats")
            print("0. Exit")
            choice = input("Choose: ")

            if choice == '1':
                title = input("Title: ")
                author = input("Author: ")
                year = int(input("Year: "))
                book = self.service.add_book(title, author, year)
                print("Added:", book)

            elif choice == '2':
                book_id = int(input("ID: "))
                self.service.delete_book(book_id)
                print("Deleted if existed.")

            elif choice == '3':
                query = input("Search: ")
                results = self.service.search_books(query)
                for b in results:
                    print(b)

            elif choice == '4':
                books = self.service.get_all_books()
                for b in books:
                    print(b)

            elif choice == '5':
                book_id = int(input("ID: "))
                status = input("Read? (y/n): ") == 'y'
                self.service.mark_book(book_id, status)

            elif choice == '6':
                total, read, top = self.service.get_stats()
                print(f"Total: {total}, Read: {read}, Top author: {top}")

            elif choice == '0':
                break