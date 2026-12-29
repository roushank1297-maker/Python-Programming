class Library:
    def __init__(self):
        self.noBooks = self.noBooks
        self.books = []

    def addBook(self, book):
        self.books.append(book)
        self.noBooks = self.books.length

    def showInfo(self):
        print(f"The library has {self.noBooks} books. The books are")
        for book in self.books:
            print(book)

l1 = Library()
l1.addBook("Roushan potter1")
l1.addBook("Roushan potter2")
l1.addBook("Roushan potter3")
l1.showInfo()