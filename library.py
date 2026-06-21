from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self):
        try:
            book_id = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            quantity = int(input("Quantity: "))
            if quantity < 0:
                raise ValueError("Quantity cannot be negative")
            book = Book(book_id,title,author,quantity)
            self.books.append(book)
            print("Add book successfully!")
        except ValueError as e:
            print(e)

    def view_books(self):
        if not self.books:
            print("Book list is empty!")
            return
        for book in self.books:
            book.show_info()

    def search_book(self):
        book_id = input("Enter book id: ")
        for book in self.books:
            if book.id.lower() == book_id.lower():
                print("Book found:")
                book.show_info()
                return
        print("Book not found")

    def delete_book(self):
        book_id = input("Enter book id: ")
        for book in self.books:
            if book.id.lower() == book_id.lower():
                self.books.remove(book)
                print("Delete successfully!")
                return
        print("Book not found")

    def add_student(self):
        student_id = input("Student ID: ")
        name = input("Name: ")
        class_name = input("Class: ")
        student = Student(student_id,name,class_name)
        self.students.append(student)
        print("Add student successfully!")

    def view_students(self):
        if not self.students:
            print("Student list is empty!")
            return
        for student in self.students:
            student.show_info()

    def search_student(self):
        student_id = input("Enter student id: ")
        for student in self.students:
            if student.id.lower() == student_id.lower():
                print("Student found:")
                student.show_info()
                return
        print("Student not found")

    def delete_student(self):
        student_id = input("Enter student id: ")
        for student in self.students:
            if student.id.lower() == student_id.lower():
                self.students.remove(student)
                print("Delete successfully!")
                return
        print("Student not found")

    def borrow_book(self):
        student_id = input("Student ID: ")
        book_id = input("Book ID: ")
        student = None
        for item in self.students:
            if item.id.lower() == student_id.lower():
                student = item
                break
        if student is None:
            print("Student not found")
            return
        for book in self.books:
            if book.id.lower() == book_id.lower():
                try:
                    book.borrow()
                    print("Borrow successfully!")
                    return
                except ValueError as e:
                    print(e)
                    return
        print("Book not found")

    def return_book(self):
        book_id = input("Book ID: ")
        for book in self.books:
            if book.id.lower() == book_id.lower():
                book.return_book()
                print("Return successfully!")
                return
        print("Book not found")