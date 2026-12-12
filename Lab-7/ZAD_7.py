import csv
import sys

import matplotlib.pyplot as plt
import numpy as np

FILE_NAME = "population_data.csv"
COUNTRY1 = "Ukraine"
COUNTRY2 = "Poland"


def load_data(file_name):
    """Читає CSV-файл (формат DataBank) і повертає:
    years      - масив років,
    data       - словник {назва країни: масив значень},
    indicator  - назва показника."""
    data = {}
    indicator = ""
    try:
        with open(file_name, "r", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            header = next(reader)

            # Стовпці з роками мають вигляд "2010 [YR2010]"
            year_cols = []
            years = []
            for i, col in enumerate(header):
                if col[:4].isdigit():
                    year_cols.append(i)
                    years.append(int(col[:4]))

            for row in reader:
                if len(row) < len(header) or not row[0]:
                    continue  # пропускаємо порожні рядки та примітки
                country = row[0].strip()
                indicator = row[2].strip()
                values = []
                for i in year_cols:
                    cell = row[i].strip()
                    # У DataBank відсутні дані позначено ".."
                    values.append(float(cell) if cell not in ("", "..") else np.nan)
                data[country] = np.array(values)

    except FileNotFoundError:
        print(f"Помилка: файл '{file_name}' не знайдено.")
        sys.exit(1)
    except PermissionError:
        print(f"Помилка: немає доступу до файлу '{file_name}'.")
        sys.exit(1)
    except (StopIteration, IndexError, ValueError) as e:
        print(f"Помилка читання даних з файлу '{file_name}': {e}")
        sys.exit(1)

    if not data:
        print("Помилка: у файлі немає даних.")
        sys.exit(1)

    return np.array(years), data, indicator


def find_country(name, data):
    """Шукає країну без урахування регістру. Повертає назву з файлу або None."""
    for country in data:
        if country.lower() == name.strip().lower():
            return country
    return None


def line_chart(years, data, indicator):
    """Лінійний графік динаміки показника для двох країн."""
    plt.figure(figsize=(9, 5))
    plt.plot(years, data[COUNTRY1], marker="o", label=COUNTRY1)
    plt.plot(years, data[COUNTRY2], marker="o", label=COUNTRY2)
    plt.title(f"{indicator}: {COUNTRY1} and {COUNTRY2}", fontsize=15)
    plt.xlabel("Year", fontsize=12)
    plt.ylabel("Indicator value", fontsize=12)
    plt.xticks(years, rotation=45)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def bar_chart(years, data, indicator):
    """Стовпчаста діаграма для країни, яку вводить користувач."""
    print("Доступні країни:", ", ".join(data.keys()))
    while True:
        name = input("Введіть назву країни для стовпчастої діаграми: ")
        country = find_country(name, data)
        if country:
            break
        print(f"Країну '{name}' не знайдено в даних. Спробуйте ще раз.")

    plt.figure(figsize=(9, 5))
    plt.bar(years, data[country], color="tab:green")
    plt.title(f"{indicator}: {country}", fontsize=15)
    plt.xlabel("Year", fontsize=12)
    plt.ylabel("Indicator value", fontsize=12)
    plt.xticks(years, rotation=45)
    plt.grid(True, axis="y")
    plt.tight_layout()
    plt.show()


def pie_chart(years, data, indicator):
    """Кругова діаграма: частка двох країн за рік, який вводить користувач."""
    print(f"Доступні роки: {years[0]} - {years[-1]}")
    while True:
        text = input("Введіть рік для кругової діаграми: ")
        if not text.strip().isdigit():
            print("Рік має бути цілим числом.")
            continue
        year = int(text)
        if year not in years:
            print("Такого року немає в даних.")
            continue
        idx = np.where(years == year)[0][0]
        values = np.array([data[COUNTRY1][idx], data[COUNTRY2][idx]])
        if np.isnan(values).any():
            print("За цей рік немає даних для однієї з країн. Оберіть інший рік.")
            continue
        break

    labels = [COUNTRY1, COUNTRY2]

    def func(pct, allvals):
        absolute = pct / 100 * np.sum(allvals)
        return f"{pct:.1f}%\n({absolute:,.0f})"

    plt.figure(figsize=(7, 7))
    wedges, texts, autotexts = plt.pie(
        values,
        labels=labels,
        autopct=lambda pct: func(pct, values),
        startangle=90,
    )
    plt.setp(autotexts, size=10, weight="bold", color="white")
    plt.title(f"{indicator}: {COUNTRY1} vs {COUNTRY2} ({year})", fontsize=15)
    plt.tight_layout()
    plt.show()


def main():
    years, data, indicator = load_data(FILE_NAME)

    # Перевірка, що обидві країни для порівняння є у файлі
    for c in (COUNTRY1, COUNTRY2):
        if c not in data:
            print(f"Помилка: у файлі немає даних для країни '{c}'.")
            sys.exit(1)

    print(f"Показник: {indicator}")
    print(f"Роки: {years[0]} - {years[-1]}")

    line_chart(years, data, indicator)   # Завдання 2
    bar_chart(years, data, indicator)    # Завдання 3
    pie_chart(years, data, indicator)    # Завдання 4


if __name__ == "__main__":
    main()
