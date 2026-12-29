def searcher():
    import time
    # some 4 seconds time consuming task
    book = "This is a book on roshu and code with roshu and good"
    time.sleep(4)

    while True:
        text = (yield)
        if text in book:
            print("Your text is in the book")
        else:
            print("Text is not in the book")

search = searcher()
next(search)
search.send("roshu")
input("Press any key")
search.send("roshu and ")
input("Press any key")
search.send("Hero ")