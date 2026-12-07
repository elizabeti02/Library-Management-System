class Member:
    def __init__(self,name,member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []
        
    def show_details(self):
        print("Member:", self.name)
        print("Member ID:", self.member_id)
        
    def borrow_book(self, title):
        self.borrowed_books.append(title)
        print("Book added to member's account!")
        
    def return_book(self, title):
        if title in self.borrowed_books:
            self.borrowed_books.remove(title)
            print("Book removed from member's account!")
            
        else:
            print("This member has not borrowed this book.")
    
    def view_borrowed_books(self):
        print("Books borrowed by", self.name)
        if len(self.borrowed_books) == 0:
            print("No borrrowed books.")
        
        else:
            for title in self.borrowed_books:
                print(title)