class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False
    def borrow(self):
        self.is_borrowed = True
        print("You borrowed:", self.title)
    def return_book(self):
        self.is_borrowed = False
        print("You returned:", self.title)

book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("How the grinch stole christmas", "Dr. Seuss")
book3 = Book("Diary of a Wimpy Kid", "Jeff Kinney")
book1.borrow()
book2.borrow()
book1.return_book()
book3.borrow()
book3.return_book()
