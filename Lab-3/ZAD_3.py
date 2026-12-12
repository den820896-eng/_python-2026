import requests
import json
import csv
import os


os.chdir(os.path.dirname(os.path.abspath(__file__)))


BASE_URL = "https://api.worldbank.org/v2"
COUNTRY = "all"                       
INDICATOR = "NY.GDP.PCAP.CD"         
YEAR = "2016"
PER_PAGE = 500
JSON_FILE = "gdp_per_capita_2016.json"
CSV_FILE = "gdp_per_capita_2016.csv"
CSV_HEADER = ["Country", "Country Code", "Year", "GDP per capita (current US$)"]
SHOW_ROWS = 5                        

def get_data(base_url, country, indicator, year, per_page):
    url = (f"{base_url}/country/{country}/indicator/{indicator}"
           f"?date={year}&format=json&per_page={per_page}")
    print("Запит:", url)

    try:
        response = requests.get(url, timeout=15)
    except requests.exceptions.ConnectionError:
        print("Помилка: немає з'єднання з сервером.")
        return None
    except requests.exceptions.Timeout:
        print("Помилка: сервер довго не відповідає.")
        return None
    except requests.exceptions.RequestException as e:
        print("Помилка HTTP-запиту:", e)
        return None

    if response.status_code != 200:
        print("Помилка отримання даних. Код відповіді:", response.status_code)
        return None

    try:
        data = response.json()
    except ValueError:
        print("Помилка: відповідь сервера не є JSON.")
        return None

    print("Дані успішно отримано.")
    return data



def check_data(data):
    
    if data is None:
        print("Дані відсутні.")
        return False

    if not isinstance(data, list) or len(data) < 2:
        
        if isinstance(data, list) and data and "message" in data[0]:
            print("API повернув помилку:", data[0]["message"])
        else:
            print("Неправильна структура даних.")
        return False

    records = data[1]
    if not records:
        print("Сервер не повернув жодного запису.")
        return False

    for item in records:
        if "country" not in item or "date" not in item or "value" not in item:
            print("У записах немає потрібних полів.")
            return False

    print("Перевірка даних пройдена. Записів:", len(records))
    return True



def save_json(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        print("Створено файл", filename)
        return True
    except OSError as e:
        print("Помилка запису файлу", filename, ":", e)
        return False


def convert_to_csv_rows(data):
    rows = []
    for item in data[1]:
        value = item["value"]
        if value is None:           
            continue
        rows.append([
            item["country"]["value"],
            item["countryiso3code"],
            item["date"],
            round(float(value), 2)
        ])
    return rows


def save_csv(rows, header, filename):
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(rows)
        print("Створено файл", filename)
        return True
    except OSError as e:
        print("Помилка запису файлу", filename, ":", e)
        return False


def show_json(filename, count):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError) as e:
        print("Не вдалося прочитати", filename, ":", e)
        return

    print("\nЗміст JSON (перші", count, "записи):")
    print("-" * 50)
    for item in data[1][:count]:
        print(json.dumps(item, ensure_ascii=False, indent=4))


def show_csv(filename, count):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            print("\nЗміст CSV (перші", count, "рядків):")
            print("-" * 50)
            for i, row in enumerate(reader):
                if i > count:
                    break
                print(", ".join(row))
    except OSError as e:
        print("Не вдалося прочитати", filename, ":", e)



def main():
    data = get_data(BASE_URL, COUNTRY, INDICATOR, YEAR, PER_PAGE)

    if not check_data(data):
        print("Програма завершена: немає коректних даних.")
        return

    if not save_json(data, JSON_FILE):
        return

    rows = convert_to_csv_rows(data)
    if not rows:
        print("Немає жодного значення для запису в CSV.")
        return

    if not save_csv(rows, CSV_HEADER, CSV_FILE):
        return

    show_json(JSON_FILE, SHOW_ROWS)
    show_csv(CSV_FILE, SHOW_ROWS)


if __name__ == "__main__":
    main()
