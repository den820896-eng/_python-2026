import csv
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))


INPUT_FILE = "gdp_per_capita_2016.csv"
VALUE_COLUMN = "GDP per capita (current US$)"

def read_csv(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            header = reader.fieldnames
    except FileNotFoundError:
        print(f"Файл {filename} не знайдено! Спочатку запустіть task1_get_data.py")
        return None, None
    except OSError as e:
        print("Помилка відкриття файлу:", e)
        return None, None

    if not rows:
        print("Файл порожній.")
        return None, None

    if VALUE_COLUMN not in header:
        print(f"У файлі немає стовпця '{VALUE_COLUMN}'.")
        return None, None

    print(f"Прочитано {len(rows)} записів із файлу {filename}")
    return header, rows



def input_number():
    while True:
        text = input("\nВведіть значення GDP per capita (US$): ").strip()
        text = text.replace(",", ".")       # дозволяємо 1000,5
        try:
            number = float(text)
        except ValueError:
            print("Помилка: потрібно ввести число (наприклад 20000).")
            continue
        if number < 0:
            print("Помилка: число не може бути від'ємним.")
            continue
        return number


def input_filename():
    bad_chars = '\\/:*?"<>|'
    while True:
        name = input("Введіть назву файлу для результатів: ").strip()
        if not name:
            print("Назва не може бути порожньою.")
            continue
        if any(ch in name for ch in bad_chars):
            print(f"Назва не може містити символи {bad_chars}")
            continue
        if not name.lower().endswith(".csv"):
            name += ".csv"
        if name == INPUT_FILE:
            print("Не можна перезаписати вихідний файл. Введіть іншу назву.")
            continue
        return name



def search_greater(rows, number):
    result = []
    for row in rows:
        try:
            value = float(row[VALUE_COLUMN])
        except (ValueError, TypeError):
            continue                        # пропускаємо пошкоджені рядки
        if value > number:
            result.append(row)
    # сортуємо від більшого до меншого
    result.sort(key=lambda r: float(r[VALUE_COLUMN]), reverse=True)
    return result

def save_results(filename, header, rows):
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=header)
            writer.writeheader()            # заголовки стовпців
            writer.writerows(rows)
        print(f"Результати збережено у файл {filename}")
        return True
    except OSError as e:
        print("Помилка запису файлу:", e)
        return False

def show_results(rows, number):
    print(f"\nКраїни, де GDP per capita > {number}:")
    print("-" * 55)
    for row in rows:
        print(f"{row['Country']:<40} {float(row[VALUE_COLUMN]):>12.2f}")
    print("-" * 55)
    print("Знайдено:", len(rows))



def main():
    header, rows = read_csv(INPUT_FILE)
    if rows is None:
        return

    while True:
        number = input_number()
        found = search_greater(rows, number)

        if not found:
            print(f"Показників, більших за {number}, немає.")
        else:
            show_results(found, number)
            filename = input_filename()
            save_results(filename, header, found)

        again = input("\nШукати ще раз? (т/н): ").strip().lower()
        if again not in ("т", "так", "y", "yes"):
            print("Роботу завершено.")
            break


if __name__ == "__main__":
    main()
