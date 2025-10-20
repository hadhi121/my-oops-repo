#Aggregation = represents a relationship where one object(the whole)
#             contains references to one or more INDEPENDENT objects(the parts).
# they are independent on one another they can exist without each other

class Library:
    def __init__(self,name):
        self.name = name
        self.books = []

    def add_book(self,x):
        self.books.append(x)

    def list_books(self):
        return [f'{x.title} by {x.author}'for x in self.books]

class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author

#library = Library('New York Public Library')

book1 = Book('Harry Potter...','J.K. Rowling')
book2 = Book('The Alchemist','Paulo Coelho')
book3 = Book('The Color of Magic','Terry Pratchet')
print(book1.title)#i deleted library but book still exists

'''library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

for x in library.list_books():
    print(x)'''