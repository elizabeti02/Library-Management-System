class Library:   

    def __init__(self):
        self.books = []
        self.borrowed_books = []
        
    def add_book(self,book):
        self.books.append(book)
        print("Book added successfully!")
        
    def view_books(self):
        print("Books in the library:")
        if len(self.books) == 0:
            print("No books available.")
        else:
            for book in self.books:
                book.show_details()
            
    def search_book(self, title):
        for book in self.books + self.borrowed_books:
            if book.title.lower() == title.lower():
                book.show_details()
                book.check_availability()
                return
        print("Book not found!")
        
    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.available:
                   book.borrow()
                   self.books.remove(book)
                   self.borrowed_books.append(book)
                   print("Book borrowed successfully!")
                else:
                   print("Book is unavailable!")
                return
        
        print("Book not found!")
            
            
    def return_book(self, title):
        for book in self.borrowed_books:
            if book.title.lower() == title.lower():
                self.borrowed_books.remove(book)
                book.available = True
                self.books.append(book)
                print("Book returned successfully!")
                return
        
        print("This book was not borrowed!")
            
            
    def view_borrowed_books(self):
        print("Borrowed books:")
        if len(self.borrowed_books) == 0:
            print("No books are currently borrowed.")
        else:
            for book in self.borrowed_books:
                book.show_details()