from book import Book


class Storage:
    # def __init__(self, filename="/Users/liziioseliani/Desktop/final-project/books.txt"):
    def __init__(self, filename="books.txt"):
        self.filename = filename

        
    def save_books(self, library):
        try:
            with open(self.filename, "w") as file:
                for book in library.books:
                    file.write(book.title + "|" + book.author + "|available\n")
                    
                for book in library.borrowed_books:
                    file.write(book.title + "|" + book.author + "|borrowed\n")
                    
            print("Library data saved!")
            
        except OSError as error:
            print("Could not save library data!")
            print(error)
    
    def load_books(self, library):
        try:
            with open(self.filename, "r") as file:
                library.books = []
                library.borrowed_books = []
                
                for line in file:
                    title, author, status = line.strip().split("|")
                    
                    book = Book(title, author)
                    
                    if status == "available":
                        library.books.append(book)
                    elif status == "borrowed":
                        book.available = False
                        library.borrowed_books.append(book)
                        
            print("Library data loaded!")
        
        except FileNotFoundError:
            print("No saved library data found yet.")
            
        except (ValueError,OSError):
            print("Could not load library data!")
            
    def check_file(self):
        try:
            with open(self.filename, "r"):
                return True
        except FileNotFoundError:
            return False