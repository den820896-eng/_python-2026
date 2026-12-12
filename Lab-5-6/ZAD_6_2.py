import json
import os


os.chdir(os.path.dirname(os.path.abspath(__file__)))


DATA_FILE = "students.json"
JUNIOR_CLASSES = [7, 8]          # молодші класи
MIN_CLASS, MAX_CLASS = 1, 11
MIN_SCHOOL, MAX_SCHOOL = 1, 300


students = [
    {"Surname": "Logvinov",   "Name": "Vasyl",    "Address": "Myru 5",          "School": 9,  "Class": 7},
    {"Surname": "Lypovyi",    "Name": "Anton",    "Address": "Naberezhna 10",   "School": 10, "Class": 10},
    {"Surname": "Popovych",   "Name": "Alina",    "Address": "Shevchenka 5",    "School": 10, "Class": 8},
    {"Surname": "Kovalenko",  "Name": "Ivan",     "Address": "Sadova 12",       "School": 9,  "Class": 8},
    {"Surname": "Shevchuk",   "Name": "Olena",    "Address": "Lisova 3",        "School": 15, "Class": 7},
    {"Surname": "Bondarenko", "Name": "Maksym",   "Address": "Tsentralna 21",   "School": 10, "Class": 7},
    {"Surname": "Tkachenko",  "Name": "Sofiia",   "Address": "Parkova 8",       "School": 9,  "Class": 11},
    {"Surname": "Kravchuk",   "Name": "Dmytro",   "Address": "Zelena 14",       "School": 15, "Class": 9},
    {"Surname": "Melnyk",     "Name": "Anna",     "Address": "Shkilna 2",       "School": 10, "Class": 8},
    {"Surname": "Moroz",      "Name": "Petro",    "Address": "Vyshneva 6",      "School": 9,  "Class": 6},
]


def save_json(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        print(f"Дані збережено у файл {filename}")
        return True
    except OSError as e:
        print("Помилка запису файлу:", e)
        return False



def load_json(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Файл {filename} не знайдено.")
    except json.JSONDecodeError:
        print(f"Файл {filename} пошкоджений (неправильний JSON).")
    except OSError as e:
        print("Помилка відкриття файлу:", e)
    return None



def input_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Поле не може бути порожнім.")


def input_int(prompt, min_value, max_value):
    while True:
        text = input(prompt).strip()
        try:
            number = int(text)
        except ValueError:
            print("Помилка: потрібно ввести ціле число.")
            continue
        if min_value <= number <= max_value:
            return number
        print(f"Число має бути від {min_value} до {max_value}.")


def input_filename(prompt):
    bad_chars = '\\/:*?"<>|'
    while True:
        name = input(prompt).strip()
        if not name:
            print("Назва не може бути порожньою.")
            continue
        if any(ch in name for ch in bad_chars):
            print(f"Назва не може містити символи {bad_chars}")
            continue
        if not name.lower().endswith(".json"):
            name += ".json"
        if name == DATA_FILE:
            print("Не можна перезаписати основний файл. Введіть іншу назву.")
            continue
        return name



def add_student(data):
    print("\nДодавання учня:")
    student = {
        "Surname": input_text("Прізвище: "),
        "Name": input_text("Ім'я: "),
        "Address": input_text("Адреса: "),
        "School": input_int("Номер школи: ", MIN_SCHOOL, MAX_SCHOOL),
        "Class": input_int("Клас: ", MIN_CLASS, MAX_CLASS),
    }
    data.append(student)
    save_json(data, DATA_FILE)


# ---------- 5. Виведення даних ----------
def show_students(data):
    if not data:
        print("Список порожній.")
        return
    print(f"\n{'Прізвище':<12} {'Ім`я':<10} {'Адреса':<16} {'Школа':>5} {'Клас':>5}")
    print("-" * 52)
    for s in data:
        print(f"{s['Surname']:<12} {s['Name']:<10} {s['Address']:<16} "
              f"{s['School']:>5} {s['Class']:>5}")


def show_file(filename):
    data = load_json(filename)
    if data is not None:
        print(f"\nЗміст файлу {filename}:")
        print(json.dumps(data, ensure_ascii=False, indent=4))


# ---------- 6. Пошук учнів школи у 7–8 класах ----------
def search_students(data):
    school = input_int("\nВведіть номер школи: ", MIN_SCHOOL, MAX_SCHOOL)

    result = []
    for s in data:
        if s["School"] == school and s["Class"] in JUNIOR_CLASSES:
            result.append({
                "Surname": s["Surname"],
                "Name": s["Name"],
                "Address": s["Address"],
            })

    if not result:
        print(f"У школі №{school} немає учнів 7–8 класів.")
        return

    print(f"\nУчні школи №{school} у 7–8 класах:")
    for s in result:
        print(f"  {s['Surname']} {s['Name']}, {s['Address']}")
    print("Знайдено:", len(result))

    filename = input_filename("Введіть назву файлу для результатів: ")
    if save_json(result, filename):
        show_file(filename)


# ---------- ГОЛОВНА ФУНКЦІЯ ----------
def main():
    # Перетворюємо словник у JSON-файл і виводимо його зміст
    if not save_json(students, DATA_FILE):
        return
    data = load_json(DATA_FILE)
    if data is None:
        return
    show_file(DATA_FILE)

    while True:
        print("\nМеню:")
        print(" 1 - Додати учня")
        print(" 2 - Переглянути учнів")
        print(" 3 - Знайти учнів школи у 7–8 класах")
        print(" 4 - Вихід")
        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            add_student(data)
        elif choice == "2":
            show_students(data)
        elif choice == "3":
            search_students(data)
        elif choice == "4":
            print("Роботу завершено.")
            break
        else:
            print("Помилка: введіть число від 1 до 4.")


if __name__ == "__main__":
    main()
