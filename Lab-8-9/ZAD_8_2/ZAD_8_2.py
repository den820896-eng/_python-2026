

import os

import matplotlib.pyplot as plt
import pandas as pd


os.chdir(os.path.dirname(os.path.abspath(__file__)))

plt.style.use("ggplot")
plt.rcParams["figure.figsize"] = (15, 5)

FILE_NAME = "comptagevelo2011.csv"
YEAR = 2011

MONTHS_UA = ["Січень", "Лютий", "Березень", "Квітень", "Травень", "Червень",
             "Липень", "Серпень", "Вересень", "Жовтень", "Листопад", "Грудень"]



df = None
for enc in ("utf-8", "latin1"):
    try:
        df = pd.read_csv(FILE_NAME, sep=None, engine="python", encoding=enc)
        break
    except UnicodeDecodeError:
        continue
    except FileNotFoundError:
        print("Помилка: файл", FILE_NAME, "не знайдено")
        raise SystemExit


if "Date" not in df.columns:
    df = df.rename(columns={df.columns[0]: "Date"})


df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
df = df.set_index("Date")


for col in df.columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(axis=1, how="all")
df = df[df.index.year == YEAR]


print("Перші рядки:")
print(df.head())
print("\nІнформація про DataFrame:")
df.info()
print("\nОписова статистика:")
print(df.describe())



per_path_total = df.sum().sort_values(ascending=False)
grand_total = int(per_path_total.sum())

print(f"\n=== Загальна кількість велосипедистів за {YEAR} рік ===")
print(per_path_total.astype(int))
print("Разом по всіх велодоріжках:", grand_total)



three_paths = list(per_path_total.index[:3])

monthly = df.groupby(df.index.month).sum()
monthly.index.name = "Month"

print("\n=== Найпопулярніший місяць ===")
for path in three_paths:
    best_month = monthly[path].idxmax()
    print(f"{path}: {MONTHS_UA[best_month - 1]} "
          f"({int(monthly[path].max())} велосипедистів)")



path = three_paths[0]
dynamics = pd.DataFrame({
    "Місяць": [MONTHS_UA[m - 1] for m in monthly.index],
    "Велосипедистів": monthly[path].astype(int).values,
})
dynamics["Зміна до попереднього місяця"] = dynamics["Велосипедистів"].diff()
dynamics["Зміна, %"] = (dynamics["Велосипедистів"].pct_change() * 100).round(1)

print(f"\n=== Динаміка за місяцями: {path} ===")
print(dynamics.to_string(index=False))


july = df[df.index.month == 7]
print(f"\nМаксимум за один день у липні ({path}):", int(july[path].max()))



plt.figure()
plt.plot(dynamics["Місяць"], dynamics["Велосипедистів"], marker="o")
plt.title(f"Кількість велосипедистів за місяцями, {path}, {YEAR} рік")
plt.xlabel("Місяць")
plt.ylabel("Кількість велосипедистів")
plt.tight_layout()
plt.savefig("bikes_2011_monthly.png", dpi=120)
plt.show()

