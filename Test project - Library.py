class book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrrow(self):
        self.is_borrowed = True
        print("The book is borrowed. ")

    def return_book(self):
        self.is_borrowed = False
        print("The book is returned. ")

my_book1 = book("Matilda","Roal Dahl")

my_book1.borrrow()
print(my_book1.is_borrowed)
my_book1.return_book()
print(my_book1.is_borrowed)

my_book2 = book("Shoe Dog","Phil Knight")

my_book2.borrrow()
print(my_book2.is_borrowed)
my_book2.return_book()
print(my_book2.is_borrowed)

my_book3 = book("Harry Potter","J.K Rowling")

my_book3.borrrow()
print(my_book3.is_borrowed)
my_book3.return_book()
print(my_book3.is_borrowed)