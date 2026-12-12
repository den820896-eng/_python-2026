
from zad_2_1 import expression, fibonacci


def read_float(text):
    while True:
        try:
            return float(input(text))
        except ValueError:
            print("Помилка: потрібно ввести число.")


while True:
    print("\nМеню:")
    print("1 - Обчислити y = e^(-x) * cos(x)")
    print("2 - Перші 8 чисел ряду Фібоначчі та їх сума")
    print("0 - Вихід")
    choice = input("Ваш вибір: ").strip()

    if choice == "1":
        x = read_float("Введіть x: ")
        print("y =", round(expression(x), 6))
    elif choice == "2":
        numbers, total = fibonacci(8)
        print("Числа Фібоначчі:", *numbers)
        print("Сума:", total)
    elif choice == "0":
        print("Кінець роботи.")
        break
    else:
        print("Немає такого пункту, спробуйте ще раз.")
