def read_positive(name):
    while True:
        try:
            value = float(input(f"Введіть {name} (додатне число): "))
        except ValueError:
            print("Помилка: потрібно ввести число.")
            continue
        if value > 0:
            return value
        print("Помилка: число має бути додатним (більше 0).")


def calc_x(a, b):
    if a < b:
        x = a / b + 5
    elif a == b:
        x = -5
    else:  # a > b
        x = (a * a - b) / b
    return x


def pyramid(n):
    width = len(" ".join(str(k) for k in range(n, 0, -1)))
    for top in range(n, 0, -1):
        row = " ".join(str(k) for k in range(top, 0, -1))
        print(row.center(width))


def read_n():
    while True:
        try:
            n = int(input("Введіть N (ціле від 1 до 10): "))
        except ValueError:
            print("Помилка: потрібно ввести ціле число.")
            continue
        if 1 <= n <= 10:
            return n
        print("Помилка: N має бути від 1 до 10.")


if __name__ == "__main__":
    a = read_positive("a")
    b = read_positive("b")
    print("X =", calc_x(a, b))

    n = read_n()
    pyramid(n)
