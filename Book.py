class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.readers = []

    def add_reader(self, name):
        if name not in self.readers:
            self.readers.append(name)
        else:
            print(name, "is already in the readers list.")

    def get_info(self):
        info = {
            "title": self.title,
            "author": self.author,
            "readers_count": len(self.readers)
        }
        return info

    def __str__(self):
        return "Title: " + self.title + " | Author: " + self.author + " | Readers: " + str(len(self.readers))

    def __lt__(self, other):
        return self.pages < other.pages


book1 = Book("Python Basics", "Ali Rezaei", 300)
book1.add_reader("Sara")
book1.add_reader("Reza")
book1.add_reader("Sara")

book2 = Book("Data Structures", "Neda Karimi", 450)
book2.add_reader("Omid")
book2.add_reader("Mina")
book2.add_reader("Sara")

print(book1)
print(book2)
print(book1.get_info())

print("book1 > book2:", book1 > book2)
if book1 > book2:
    print(book1.title, "has more pages than", book2.title)
elif book1 < book2:
    print(book2.title, "has more pages than", book1.title)
else:
    print("Both books have the same number of pages")