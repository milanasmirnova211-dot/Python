import os
from abc import ABC, abstractmethod
class Person(ABC):
    def init(self, name):
        self.name = name
    @abstractmethod
    def info(self):
        return f"Имя: {self.name}"
        pass

class Book:
    def init(self, title, author):
        self.title = title         
        self.__author = author       
        self.__status = "доступна"    

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author
    
    def get_status(self):
        return self.__status

    def set_status(self, new_status):
        allowed = ["доступна", "выдана"]
        if new_status in allowed:
            self.__status = new_status
        else:
            print(f"Статус '{new_status}' не существует")

    
class Reader(Person):
    def __init(self, name):
        Person.init(self, name)
        self.my_books = []
    def info(self):
        return f"Читатель: {self.name}"

class Librarian(Person):
    def init(self, name):
        Person.init(self, name)
    def info(self):
        return f"Библиотекарь: {self.name}"

class Library:
    def init(self):
        self.books = []
        self.readers = []
        self.load_data()
    
    def load_data(self):
        if os.path.exists("books.txt"):
            file = open("books.txt", "r", encoding="utf-8")
            for line in file:
                if line.strip() != "":
                    data = line.strip().split(";")
                    book = Book(data[0], data[1])
                    book.status = data[2]
                    self.books.append(book)
            file.close()
        
        if os.path.exists("readers.txt"):
            file = open("readers.txt", "r", encoding="utf-8")
            for line in file:
                if line.strip() != "":
                    data = line.strip().split(";")
                    reader = Reader(data[0])
                    if len(data) > 1:
                        for i in range(1, len(data)):
                            reader.my_books.append(data[i])
                    self.readers.append(reader)
            file.close()
    
    def save_data(self):
        file = open("books.txt", "w", encoding="utf-8")
        for book in self.books:
            file.write(f"{book.title};{book.author};{book.status}\n")
        file.close()
        
        file = open("readers.txt", "w", encoding="utf-8")
        for reader in self.readers:
            books_str = ";".join(reader.my_books)
            file.write(f"{reader.name};{books_str}\n")
        file.close()
    
    def run(self):
        print("БИБЛИОТЕКА")
        
        while True:
            print("\nВыберите роль:")
            print("1. Библиотекарь")
            print("2. Читатель")
            print("0. Выйти")
            
            choice = input("Ваш выбор: ")
            
            if choice == "1":
                self.librarian_work()
            elif choice == "2":
                self.reader_work()
            elif choice == "0":
                self.save_data()
                print("До свидания!")
                break
    
    def librarian_work(self):
        print("\nБИБЛИОТЕКАРЬ")
        
        while True:
            print("\nМеню:")
            print("1. Добавить книгу")
            print("2. Удалить книгу")
            print("3. Новый читатель")
            print("4. Список читателей")
            print("5. Список книг")
            print("0. Назад")
            
            choice = input("Что делать: ")
            
            if choice == "1":
                title = input("Название книги: ")
                author = input("Автор книги: ")
                book = Book(title, author)
                self.books.append(book)
                print("Книга добавлена")
            
            elif choice == "2":
                print("\nСписок книг:")
                count = 1
                for book in self.books:
                    print(f"{count}. {book.title} ({book.author}) - {book.status}")
                    count += 1
                    num = input("Номер книги для удаления: ")
                if num.isdigit():
                    num = int(num)
                    if num >= 1 and num <= len(self.books):
                        self.books.pop(num - 1)
                        print("Книга удалена")
                    else:
                        print("Неверный номер")
                else:
                    print("Введите число")
            
            elif choice == "3":
                name = input("Имя нового читателя: ")
                reader = Reader(name)
                self.readers.append(reader)
                print("Читатель добавлен")
            
            elif choice == "4":
                print("\nСписок читателей:")
                for reader in self.readers:
                    print(f"{reader.name} - книг: {len(reader.my_books)}")
            
            elif choice == "5":
                print("\nСписок книг:")
                for book in self.books:
                    print(f"{book.title} ({book.author}) - {book.status}")
            
            elif choice == "0":
                break
    
    def reader_work(self):
        name = input("Ваше имя: ")
        
        reader = None
        for r in self.readers:
            if r.name == name:
                reader = r
                break
        
        if reader == None:
            reader = Reader(name)
            self.readers.append(reader)

        while True:
            print("\nМеню:")
            print("1. Посмотреть доступные книги")
            print("2. Взять книгу")
            print("3. Вернуть книгу")
            print("4. Мои книги")
            print("0. Назад")
            
            choice = input("Что делать: ")
            
            if choice == "1":
                print("\nДоступные книги:")
                found = False
                for book in self.books:
                    if book.status == "доступна":
                        print(f"{book.title} ({book.author})")
                        found = True
                
                if not found:
                    print("Нет доступных книг")
            
            elif choice == "2":
                available_books = []
                for book in self.books:
                    if book.status == "доступна":
                        available_books.append(book)
                
                if len(available_books) == 0:
                    print("Нет доступных книг!")
                    continue
                
                print("\nДоступные книги:")
                count = 1
                for book in available_books:
                    print(f"{count}. {book.title} ({book.author})")
                    count += 1
                
                num = input("Номер книги: ")
                if num.isdigit():
                    num = int(num)
                    if num >= 1 and num <= len(available_books):
                        book = available_books[num - 1]
                        book.status = "выдана"
                        reader.my_books.append(book.title)
                        print("Книга взята!")
                    else:
                        print("Неверный номер")
                else:
                    print("Введите число")
            
            elif choice == "3":
                if len(reader.my_books) == 0:
                    print("У вас нет книг")
                    continue
                
                print("\nВаши книги:")
                count = 1
                for title in reader.my_books:
                    print(f"{count}. {title}")
                    count += 1
                
                num = input("Номер книги для возврата: ")
                if num.isdigit():
                    num = int(num)
                    if num >= 1 and num <= len(reader.my_books):
                        title = reader.my_books[num - 1]
                        
                        for book in self.books:
                            if book.title == title:
                                book.status = "доступна"
                                break
                        
                        reader.my_books.pop(num - 1)
                        print("Книга возвращена")
                    else:
                        print("Неверный номер")
                else:
                    print("Введите число")
            
            elif choice == "4":
                if len(reader.my_books) == 0:
                    print("У вас нет книг")
                else:
                    print("\nВаши книги:")
                    for title in reader.my_books:
                        print(f"- {title}")
            
            elif choice == "0":
                break

library = Library()
library.run()


