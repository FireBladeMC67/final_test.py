class Book:
    def __init__(self, title, genre, author, is_borrowed=False):
        self.title = title
        self.genre = genre
        self.author = author
        self.is_borrowed = is_borrowed

    def borrow(self):
        if self.is_borrowed:
            return False
        self.is_borrowed = True
        return True

    def return_book(self):
        self.is_borrowed = False

    def __str__(self):
        status = "выдана" if self.is_borrowed else "в наличии"
        return f"{self.title} by {self.author.name} [{self.genre}] - {status}"
