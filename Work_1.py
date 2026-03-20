import os
from abc import ABC, abstractmethod
import pickle




class Library:
    def __init__(self):
        self.system = LibrarySystem()
    
    def clear_console(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def run(self):
        while True:
            self.clear_console()
            print("="*50)
            print("ДОБРО ПОЖАЛОВАТЬ В БИБЛИОТЕКУ")
            print("="*50)
            print("\nВыберите роль:")
            print("1. Библиотекарь")
            print("2. Пользователь")
            print("0. Выйти")
            
            choice = input("\nВаш выбор: ")
            
            if choice == '1':
                self.librarian_menu()
            elif choice == '2':
                self.user_login()
            elif choice == '0':
                self.system.save_data()
                print("До свидания!")
                break
            else:
                input("Неверный выбор. Нажмите Enter...")
    
    def librarian_menu(self):
        while True:
            self.clear_console()
            print("="*50)
            print("МЕНЮ БИБЛИОТЕКАРЯ")
            print("="*50)
            print("\n1. Добавить книгу")
            print("2. Удалить книгу")
            print("3. Зарегистрировать пользователя")
            print("4. Список всех пользователей")
            print("5. Список всех книг")
            print("0. Назад")
            
            choice = input("\nВаш выбор: ")
            
            if choice == '1':
                title = input("Введите название книги: ")
                author = input("Введите автора книги: ")
                self.system.add_book(title, author)
                input("\nНажмите Enter...")
            elif choice == '2':
                title = input("Введите название книги для удаления: ")
                self.system.remove_book(title)
                input("\nНажмите Enter...")
            elif choice == '3':
                name = input("Введите имя пользователя: ")
                self.system.register_user(name)
                input("\nНажмите Enter...")
            elif choice == '4':
                self.system.show_all_users()
                input("\nНажмите Enter...")
            elif choice == '5':
                self.system.show_all_books()
                input("\nНажмите Enter...")
            elif choice == '0':
                break
            else:
                input("Неверный выбор. Нажмите Enter...")
    
    def user_login(self):
        self.clear_console()
        print("="*50)
        print("ВХОД ДЛЯ ПОЛЬЗОВАТЕЛЯ")
        print("="*50)
        
        self.system.show_all_users()
        
        name = input("\nВведите ваше имя: ")
        user = self.system.find_user_by_name(name)
        
        if not user:
            print(f"\nПользователь '{name}' не найден!")
            choice = input("Хотите зарегистрироваться? (1 - Да, 0 - Нет): ")
            if choice == '1':
                self.system.register_user(name)
                user = self.system.find_user_by_name(name)
            else:
                input("Нажмите Enter...")
                return
        
        if user:
            self.user_menu(user.get_name())
    
    def user_menu(self, user_name):
        while True:
            self.clear_console()
            print("="*50)
            print(f" ЗДРАВСТВУЙТЕ, {user_name.upper()}!")
            print("="*50)
            print("\n1. Просмотреть доступные книги")
            print("2. Взять книгу")
            print("3. Вернуть книгу")
            print("4. Мои книги")
            print("0. Выйти")
            
            choice = input("\nВаш выбор: ")
            
            if choice == '1':
                self.system.show_available_books()
                input("\nНажмите Enter...")
            elif choice == '2':
                self.system.show_available_books()
                book_title = input("\nВведите название книги: ")
                self.system.borrow_book(user_name, book_title)
                input("\nНажмите Enter...")
            elif choice == '3':
                self.system.show_user_books(user_name)
                book_title = input("\nВведите название книги для возврата: ")
                self.system.return_book(user_name, book_title)
                input("\nНажмите Enter...")
            elif choice == '4':
                self.system.show_user_books(user_name)
                input("\nНажмите Enter...")
            elif choice == '0':
                break
            else:
                input("Неверный выбор. Нажмите Enter...")










class Entity(ABC):
    @abstractmethod
    def to_string(self):
        pass
    
    @abstractmethod
    def save_format(self):
        pass




class Book(Entity):
    def __init__(self, title, author, status="доступна"):
        self.__title = title
        self.__author = author
        self.__status = status
    
    def get_title(self):
        return self.__title
    
    def get_author(self):
        return self.__author
    
    def get_status(self):
        return self.__status
    
    def set_status(self, status):
        if status in ["доступна", "выдана"]:
            self.__status = status
    
    def to_string(self):
        return f"{self.__title} | {self.__author} | {self.__status}"
    
    def save_format(self):
        return f"{self.__title},{self.__author},{self.__status}"

class Person(Entity):
    def __init__(self, name):
        self.__name = name
    
    def get_name(self):
        return self.__name
    
    def to_string(self):
        return f"Имя: {self.__name}"
    
    def save_format(self):
        return self.__name




class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self.__borrowed_books = []
    
    def get_borrowed_books(self):
        return self.__borrowed_books.copy()
    
    def borrow_book(self, book_title):
        if book_title not in self.__borrowed_books:
            self.__borrowed_books.append(book_title)
    
    def return_book(self, book_title):
        if book_title in self.__borrowed_books:
            self.__borrowed_books.remove(book_title)
            return True
        return False
    
    def to_string(self):
        books = ", ".join(self.__borrowed_books) if self.__borrowed_books else "нет книг"
        return f"Пользователь: {self.get_name()} | Взятые книги: {books}"
    
    def save_format(self):
        books_str = ";".join(self.__borrowed_books)
        return f"{self.get_name()},{books_str}"



class Librarian(Person):
    def __init__(self, name="Библиотекарь"):
        super().__init__(name)
    
    def to_string(self):
        return f"Библиотекарь: {self.get_name()}"






class LibrarySystem():
    def __init__(self):
        self.__books = []
        self.__users = []
        self.__librarian = Librarian()
        
        app_folder = os.path.dirname(os.path.abspath(__file__))
        self.data_folder = os.path.join(app_folder, "library_data")
        
        if not os.path.exists(self.data_folder):
            os.makedirs(self.data_folder)
            print(f"Создана папка для файлов: {self.data_folder}")
        
        self.__data_file = os.path.join(self.data_folder, 'library_data.pkl')
        
        self.load_data()
    
    def load_data(self):
        try:
            with open(self.__data_file, 'rb') as file:
                data = pickle.load(file)
                self.__books = data.get('books', [])
                self.__users = data.get('users', [])
                print("Данные успешно загружены")
                
                if not self.__books:
                    self.__create_default_books()
                if not self.__users:
                    self.__create_default_user()
                    
        except FileNotFoundError:
            print("Файл с данными не найден. Создание данные по умолчанию...")
            self.__create_default_books()
            self.__create_default_user()
            self.save_data()
        except Exception as e:
            print(f"Ошибка при загрузке данных: {e}")
            print("Создание данные по умолчанию...")
            self.__create_default_books()
            self.__create_default_user()
    
    def save_data(self):
        try:
            data = {
                'books': self.__books,
                'users': self.__users
            }
            with open(self.__data_file, 'wb') as file:
                pickle.dump(data, file)
            print("Данные сохранены в файл")
        except Exception as e:
            print(f"Ошибка при сохранении данных: {e}")
    
    def __create_default_books(self):
        default_books = [
            Book("Война и мир", "Лев Толстой"),
            Book("Преступление и наказание", "Федор Достоевский"),
            Book("Мастер и Маргарита", "Михаил Булгаков"),
            Book("Евгений Онегин", "Александр Пушкин"),
        ]
        self.__books.extend(default_books)
    
    def __create_default_user(self):
        self.__users.append(User("Иван Петров"))
    
    def find_book_by_title(self, title):
        for book in self.__books:
            if book.get_title().lower() == title.lower():
                return book
        return None
    
    def find_user_by_name(self, name):
        for user in self.__users:
            if user.get_name().lower() == name.lower():
                return user
        return None
    
    def add_book(self, title, author):
        book = Book(title, author)
        self.__books.append(book)
        print(f"Книга '{title}' добавлена")
        self.save_data()
             
    def remove_book(self, title):
        book = self.find_book_by_title(title)
        if book:
            if book.get_status() == "выдана":
                print(f"Книга '{title}' не может быть удалена, так как она выдана читателю")
            else:
                self.__books.remove(book)
                print(f"Книга '{title}' удалена")
                self.save_data()
        else:
            print(f"Книга '{title}' не найдена")
    
    def register_user(self, name):
        if self.find_user_by_name(name):
            print(f"Пользователь '{name}' уже существует")
        else:
            user = User(name)
            self.__users.append(user)
            print(f"Пользователь '{name}' зарегистрирован")
            self.save_data()
    
    def show_all_users(self):
        if not self.__users:
            print("Нет зарегистрированных пользователей")
        else:
            print("\n" + "="*50)
            print("СПИСОК ВСЕХ ПОЛЬЗОВАТЕЛЕЙ:")
            print("="*50)
            for i, user in enumerate(self.__users, 1):
                print(f"{i}. {user.to_string()}")
    
    def show_all_books(self):
        if not self.__books:
            print("В библиотеке нет книг")
        else:
            print("\n" + "="*50)
            print("СПИСОК ВСЕХ КНИГ:")
            print("="*50)
            for i, book in enumerate(self.__books, 1):
                status_icon = "✅" if book.get_status() == "доступна" else "📕"
                print(f"{i}. {status_icon} {book.to_string()}")
    
    def show_available_books(self):
        available_books = [b for b in self.__books if b.get_status() == "доступна"]
        if not available_books:
            print("Нет доступных книг")
        else:
            print("\n" + "="*50)
            print("ДОСТУПНЫЕ КНИГИ:")
            print("="*50)
            for i, book in enumerate(available_books, 1):
                print(f"{i}. {book.get_title()} - {book.get_author()}")
    
    def borrow_book(self, user_name, book_title):
        user = self.find_user_by_name(user_name)
        if not user:
            print(f"Пользователь '{user_name}' не найден")
            return
        
        book = self.find_book_by_title(book_title)
        if not book:
            print(f"Книга '{book_title}' не найдена")
            return
        
        if book.get_status() == "выдана":
            print(f"Книга '{book_title}' уже выдана")
            return
        
        book.set_status("выдана")
        user.borrow_book(book_title)
        print(f"Книга '{book_title}' выдана пользователю {user_name}")
        self.save_data()
    
    def return_book(self, user_name, book_title):
        user = self.find_user_by_name(user_name)
        if not user:
            print(f"Пользователь '{user_name}' не найден")
            return
        
        if user.return_book(book_title):
            book = self.find_book_by_title(book_title)
            if book:
                book.set_status("доступна")
            print(f"Книга '{book_title}' возвращена")
            self.save_data()
        else:
            print(f"У вас нет книги '{book_title}'")
    
    def show_user_books(self, user_name):
        user = self.find_user_by_name(user_name)
        if not user:
            print(f"Пользователь '{user_name}' не найден")
            return
        
        borrowed = user.get_borrowed_books()
        if not borrowed:
            print(f"У пользователя {user_name} нет взятых книг")
        else:
            print(f"\nКНИГИ, ВЗЯТЫЕ {user_name.upper()}:")
            for i, book_title in enumerate(borrowed, 1):
                print(f"{i}. {book_title}")


if __name__ == "__main__":
    app = Library()
    app.run()
