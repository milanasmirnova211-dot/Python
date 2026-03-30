import os
import pickle
from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def info(self):
        return f"Имя: {self.name}"

class Book:
    def __init__(self, title, author):
        self.title = title         
        self.__author = author       
        self.__status = "доступна"    

    def get_title(self):
        return self.title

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
    
    # Добавляем property для удобства доступа к status
    @property
    def status(self):
        return self.__status
    
    @status.setter
    def status(self, value):
        self.set_status(value)

class Reader(Person):
    def __init__(self, name):
        super().__init__(name)
        self.my_books = []
    
    def info(self):
        return f"Читатель: {self.name}"

class Librarian(Person):
    def __init__(self, name):
        super().__init__(name)
    
    def info(self):
        return f"Библиотекарь: {self.name}"

class Library:
    def __init__(self):
        self.books = []
        self.readers = []
        self.load_data()
    
    def load_data(self):
        """Загрузка данных из файла с помощью pickle"""
        try:
            if os.path.exists("library_data.pkl"):
                with open("library_data.pkl", "rb") as f:
                    data = pickle.load(f)
                    self.books = data.get("books", [])
                    self.readers = data.get("readers", [])
                print("Данные успешно загружены")
            else:
                print("Файл с данными не найден. Создана новая библиотека")
        except Exception as e:
            print(f"Ошибка при загрузке данных: {e}")
            print("Создана новая библиотека")
    
    def save_data(self):
        """Сохранение данных в файл с помощью pickle"""
        try:
            data = {
                "books": self.books,
                "readers": self.readers
            }
            with open("library_data.pkl", "wb") as f:
                pickle.dump(data, f)
            print("Данные успешно сохранены")
            return True
        except Exception as e:
            print(f"Ошибка при сохранении данных: {e}")
            return False
    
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
                if len(self.books) == 0:
                    print("Нет книг для удаления")
                    continue
                
                print("\nСписок книг:")
                for i, book in enumerate(self.books, 1):
                    print(f"{i}. {book.title} ({book.get_author()}) - {book.get_status()}")
                
                num = input("Номер книги для удаления: ")
                if num.isdigit():
                    num = int(num)
                    if 1 <= num <= len(self.books):
                        self.books.pop(num - 1)
                        print("Книга удалена")
                    else:
                        print("Неверный номер")
                else:
                    print("Введите число")
            
            elif choice == "3":
                name = input("Имя нового читателя: ")
                # Проверяем, нет ли уже такого читателя
                existing = any(r.name == name for r in self.readers)
                if existing:
                    print("Читатель с таким именем уже существует")
                else:
                    reader = Reader(name)
                    self.readers.append(reader)
                    print("Читатель добавлен")
            
            elif choice == "4":
                if len(self.readers) == 0:
                    print("Нет читателей")
                else:
                    print("\nСписок читателей:")
                    for reader in self.readers:
                        print(f"{reader.name} - книг: {len(reader.my_books)}")
            
            elif choice == "5":
                if len(self.books) == 0:
                    print("Нет книг")
                else:
                    print("\nСписок книг:")
                    for book in self.books:
                        print(f"{book.title} ({book.get_author()}) - {book.get_status()}")
            
            elif choice == "0":
                break
    
    def reader_work(self):
        name = input("Ваше имя: ")
        
        reader = None
        for r in self.readers:
            if r.name == name:
                reader = r
                break
        
        if reader is None:
            reader = Reader(name)
            self.readers.append(reader)
            print(f"Добро пожаловать, {name}! Вы добавлены в систему")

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
                    if book.get_status() == "доступна":
                        print(f"{book.title} ({book.get_author()})")
                        found = True
                
                if not found:
                    print("Нет доступных книг")
            
            elif choice == "2":
                available_books = [book for book in self.books if book.get_status() == "доступна"]
                
                if len(available_books) == 0:
                    print("Нет доступных книг!")
                    continue
                
                print("\nДоступные книги:")
                for i, book in enumerate(available_books, 1):
                    print(f"{i}. {book.title} ({book.get_author()})")
                
                num = input("Номер книги: ")
                if num.isdigit():
                    num = int(num)
                    if 1 <= num <= len(available_books):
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
                for i, title in enumerate(reader.my_books, 1):
                    print(f"{i}. {title}")
                
                num = input("Номер книги для возврата: ")
                if num.isdigit():
                    num = int(num)
                    if 1 <= num <= len(reader.my_books):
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

if __name__ == "__main__":
    library = Library()
    library.run()