from book import Book
from library import Library
from storage import Storage



# books = ["Harry Potter", "The catcher in the Rye", "Matilda", "Pride and Prejudice", "The Shining", "Frankenstein", "Crime and Punishment", "The Animal Farm", "1984", "Jane Eyre", "Wuthering Heights"]

# book_authors ={
#     "Pride and Prejudice":"Jane Austen",
#     "The Shining": "Stephen King",
#     "Frankenstein": "Mary Shelley",
#     "Crime and Punishment": "Fyodor Dostoevsky",
#     "The Animal Farm": "George Orwell",
#     "1984": "George Orwell",
#     "Jane Eyre": "Charlotte Bronte",
#     "Wuthering Heights": "Emily Bronte",
#     "Matilda": "Roald Dahl"
#     }
# borrowed_books = []

library = Library()

# for title in books:
#     author = book_authors.get(title, "Author not recorded")
#     library.books.append(Book(title, author))
    
storage = Storage()
storage.load_books(library)

# def view_books():
#     print("Books in the library:")
#     for book in books:
#         print(book, "-", book_authors.get(book, "Author not recorded"))
        
# def add_book():
#     new_book = input("Enter the book title:")
#     new_author = input("Enter the author's name:")
#     if new_book.strip() == "" or new_author.strip() == "":
#         print("Book title and author cannot be empty!")
    
#     elif new_book.lower () in [book.lower() for book in books + borrowed_books]:
#         print("This book is already in the library!")
    
#     else:
#         books.append(new_book)
#         book_authors[new_book] = new_author
#         print("Book added successfully!")
    
# def search_book():
#     book_to_search = input("Which book are you looking for?")
    
#     if book_to_search.strip() == "":
#         print("Please enter a book title!")
    
#     else:
#         found = False
        
#         for book in books:
#             if book.lower() == book_to_search.lower():
#                 print("Book found!")
#                 print("Author:", book_authors.get(book, "Author not recorded"))
#                 found = True
                
#         if found == False:
#             print("Book not found")
        
# def borrow_book():
#     book_to_borrow = input("Which book do you want to borrow?")
#     found = False
    
#     for book in books:
#         if book.lower() == book_to_borrow.lower():
#             books.remove(book)
#             borrowed_books.append(book)
#             print("Book borrowed successfully!")
#             found = True
#             break
        
#     if found == False:
#         print("Sorry, this book is unavailable!")
        
# def return_book():
#     returned_book = input("Which book do you want to return?")
#     found = False
    
#     for book in borrowed_books:
#         if book.lower() == returned_book.lower():
#             borrowed_books.remove(book)
#             books.append(book)
#             print("Book returned successfully!")
#             found = True
#             break
            
#     if found == False:
#         print(("This book was not borrowed!"))
        
# def view_borrowed_books():
#     print("Borrowed books:")
    
#     if len(borrowed_books) == 0:
#         print("No books are currently borrowed.")
        
#     else:
#         for book in borrowed_books:
#             print(book, "-", book_authors.get(book, "Author not recorded"))

while True:
    print("\n===LIBRARY SYSTEM===")
    print("1. View books")
    print("2. Add a book")
    print("3. Search for a book")
    print("4. Borrow a book")
    print("5. Return a book")
    print("6. View borrowed books")
    print("7. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == "1":
        library.view_books()
            
    elif choice == "2":
        title = input("Enter the book title:")
        author = input("Enter the author's name:")
        
        if title.strip() == "" or author.strip() == "":
            print("Book title and author cannot be empty!")
        
        else:
            library.add_book(Book(title, author))
            
            storage.save_books(library)
        
        
    elif choice == "3":
       title = input("Which book are you looking for?")
       library.search_book(title)
                
    elif choice == "4":
       title = input("Which book do you want to borrow?")
       library.borrow_book(title)
       
       storage.save_books(library)
       
       
    elif choice == "5":
        title = input("Which book do you want to return?")
        library.return_book(title)
        
        storage.save_books(library)
                
    elif choice == "6":
       library.view_borrowed_books()
       
    elif choice == "7":
        print("Thank you for using the library system!")
        break
    
    else:
       print("Invalid option. Please try again.")
