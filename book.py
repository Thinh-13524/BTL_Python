from abc import ABC, abstractmethod

class Person(ABC):
    @abstractmethod
    def show_info(self):
        pass

class Book(Person):
    def __init__(self, book_id, title, author, quantity):
        self.id = book_id
        self.title = title
        self.author = author
        self.__quantity = quantity

    @property
    def quantity(self):
        return self.__quantity

    def borrow(self):
        if self.__quantity <= 0:
            raise ValueError("Book out of stock")
        self.__quantity -= 1

    def return_book(self):
        self.__quantity += 1

    def show_info(self):
        print(
            f"{self.id} | "
            f"{self.title} | "
            f"{self.author} | "
            f"{self.__quantity}"
        )