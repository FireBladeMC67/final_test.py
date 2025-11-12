from db.connection import init_db
from services import library_service as service

def main_menu():
    while True:
        print("\n=== Library Manager Pro ===")
        print("1. Добавить автора")
        print("2. Показать всех авторов")
        print("3. Добавить книгу")
        print("4. Показать все книги")
        print("5. Выдать книгу")
        print("6. Вернуть книгу")
        print("7. Аналитика по жанрам")
        print("0. Выход")

        choice = input("Выберите действие: ")
        if choice == "1":
            name = input("Имя автора: ")
            email = input("Email: ")
            bio = input("Биография: ")
            service.add_author(name, email, bio)
            print("Автор добавлен!")
        elif choice == "2":
            authors = service.list_authors()
            for a in authors:
                print(f"{a['id']}: {a['name']} ({a['email']})")
        elif choice == "0":
            break

if __name__ == "__main__":
    init_db()
    main_menu()
