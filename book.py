class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True
        
    def show_details(self):
        print("Title:", self.title)
        print("Author:", self.author)
        
    def borrow(self):
        self.available = False
            
            
    def return_book(self):
        if not self.available:
            self.available = True
            print("Book returned successfully")
        else:
            print("This book has not been borrowed!")
            
            
    def check_availability(self):
        if self.available:
            print("Available")
        else:
            print("Borrowed")