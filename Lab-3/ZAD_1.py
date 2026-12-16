

PARTS_OF_WORLD = ("Європа", "Азія", "Африка", "Америка",
                  "Австралія і Океанія", "Антарктида")


UA_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"


countries = {
    "Україна":  {"площа": 603.6,  "населення": 37.0,   "частина світу": "Європа"},
    "Польща":   {"площа": 312.7,  "населення": 37.6,   "частина світу": "Європа"},
    "Франція":  {"площа": 551.7,  "населення": 68.2,   "частина світу": "Європа"},
    "Єгипет":   {"площа": 1001.5, "населення": 112.0,  "частина світу": "Африка"},
    "Нігерія":  {"площа": 923.8,  "населення": 223.8,  "частина світу": "Африка"},
    "Китай":    {"площа": 9597.0, "населення": 1410.0, "частина світу": "Азія"},
    "Японія":   {"площа": 377.9,  "населення": 124.5,  "частина світу": "Азія"},
    "Індія":    {"площа": 3287.3, "населення": 1428.6, "частина світу": "Азія"},
    "Бразилія": {"площа": 8515.8, "населення": 216.4,  "частина світу": "Америка"},
    "Канада":   {"площа": 9984.7, "населення": 40.1,   "частина світу": "Америка"},
}




def print_header():
    """Виводить заголовок таблиці."""
    print(f"{'Країна':<16}{'Площа, тис. км²':>17}{'Населення, млн':>17}   Частина світу")
    print("-" * 75)


def print_row(name, info):
    """Виводить один рядок таблиці (одну країну)."""
    print(f"{name:<16}{info['площа']:>17}{info['населення']:>17}   {info['частина світу']}")


def ua_sort_key(word):
    """Ключ для сортування українських слів за абеткою.
    Кожна літера замінюється її номером в українській абетці."""
    return [UA_ALPHABET.find(letter) for letter in word.lower()]


def read_positive_number(prompt):
    """Зчитує додатне число. Якщо введено не число або число <= 0 - ValueError."""
    text = input(prompt).strip().replace(",", ".")
    try:
        value = float(text)
    except ValueError:
        raise ValueError(f"'{text}' не є числом")
    if value <= 0:
        raise ValueError("число має бути більшим за нуль")
    return value


def choose_part_of_world():
    """Дає обрати частину світу за номером зі списку."""
    for number, part in enumerate(PARTS_OF_WORLD, start=1):
        print(f"  {number}. {part}")
    text = input("Номер частини світу: ").strip()
    try:
        number = int(text)
    except ValueError:
        raise ValueError(f"'{text}' не є цілим числом")
    if not 1 <= number <= len(PARTS_OF_WORLD):
        raise ValueError("частини світу з таким номером немає")
    return PARTS_OF_WORLD[number - 1]




def print_all(data):
    """Виводить на екран усі записи словника."""
    if not data:
        print("Словник порожній.")
        return
    print_header()
    for name, info in data.items():
        print_row(name, info)
    print(f"Усього країн: {len(data)}")


def add_country(data):
    """Додає нову країну до словника."""
    try:
        name = input("Назва країни: ").strip()
        if not name:
            raise ValueError("назва не може бути порожньою")
        if name in data:
            raise ValueError(f"країна '{name}' вже є у словнику")
        area = read_positive_number("Площа (тис. км²): ")
        population = read_positive_number("Населення (млн осіб): ")
        part = choose_part_of_world()
    except ValueError as error:
        print("Помилка введення:", error)
        print("Країну не додано.")
    else:
        data[name] = {"площа": area, "населення": population, "частина світу": part}
        print(f"Країну '{name}' додано.")


def delete_country(data):
    """Видаляє країну зі словника за назвою (ключем)."""
    name = input("Назва країни для видалення: ").strip()
    try:
        del data[name]
    except KeyError:
        print(f"Помилка: країни '{name}' немає у словнику.")
    else:
        print(f"Країну '{name}' видалено.")


def print_sorted(data):
    """Виводить вміст словника за відсортованими ключами (назвами країн)."""
    if not data:
        print("Словник порожній.")
        return
    sorted_names = sorted(data.keys(), key=ua_sort_key)
    print_header()
    for name in sorted_names:
        print_row(name, data[name])


def find_africa_asia(data):
    """Шукає країни, розміщені в Африці або в Азії, і друкує їх назви."""
    result = []
    for name, info in data.items():
        if info["частина світу"] in ("Африка", "Азія"):
            result.append(name)

    if result:
        print("Так, серед заданих країн є розміщені в Африці або в Азії:")
        for name in result:
            print(f"  {name} ({data[name]['частина світу']})")
    else:
        print("Ні, серед заданих країн немає розміщених в Африці або в Азії.")
    return result




def main():
    while True:
        print("\n========== МЕНЮ ==========")
        print("1 - Показати всі країни")
        print("2 - Додати країну")
        print("3 - Видалити країну")
        print("4 - Показати країни за алфавітом")
        print("5 - Країни Африки або Азії")
        print("0 - Вихід")
        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            print_all(countries)
        elif choice == "2":
            add_country(countries)
        elif choice == "3":
            delete_country(countries)
        elif choice == "4":
            print_sorted(countries)
        elif choice == "5":
            find_africa_asia(countries)
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Помилка: такого пункту меню немає. Введіть число від 0 до 5.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nПрограму перервано.")
