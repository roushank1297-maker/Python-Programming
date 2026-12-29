class Library:
    def __init__(self, list, name):
        self.booklist = list
        self.name = name
        self.lendDict = {}

    def displayBooks(self):
        print("We have following books in the library: {self.name}")
        for book in self.booklist:
            print(book)

    def lendBook(self, user, book):
        if book not in self.lendDict.key():
            self.lendDict.update({book:user})
            print("Lender-Book database has been updated. you can take the book now")
        else:
            print(f"Book is already being used by {self.lendDict[book]}")

    def addBook(self, book):
        self.booklist.append(book)
        print("Book has been added to the book list")

    def returnBook(self, book):
        self.booklist.remove(book)

if __name__ == '__main__':
    roshu = Library(['python', 'Rich Daddy poor Daddy', 'roshu potter', 'C++ basics'])

while(True):
    print(f"Welcome to the {roshu.name} library. Enter your choice to continue")
    print("1. Display Books")
    print("2. Lend a Book")
    print("3. Add a Book")
    print("4. Return a Book")
    user_choice = int(input())

    if user_choice == 1:
        roshu.displayBooks()

    elif user_choice == 2:
        book = input("Enter the name of the book you want to lend:")
        user = input("Enter your name")
        roshu.lendBook(user, book)

    elif user_choice == 3:
            book = input("Enter the name of the book you want to add:")
            roshu.addBook(book)

    elif user_choice == 4:
            book = input("Enter the name of the book you want to return:")
            roshu.returnBook(book)

    else:
         print("Not a valid option")

    print("Press q to quit and c to continue")
    while(user_choice2 == "c" and user_choice2 == "q"):
        user_choice2 = input()
        if user_choice2 == "q"
            exit()

        elif user_choice2 == "c":
            continue