import os

import pandas as pd
import requests


os.chdir(os.path.dirname(os.path.abspath(__file__)))


BASE_URL = "https://api.worldbank.org/v2"
YEAR = "2016"
INPUT_FILE = "gdp_per_capita_2016.csv"
EXTENDED_FILE = "gdp_per_capita_2016_extended.csv"
RESULT_FILE = "gdp_analysis_results.csv"
EXTRA_INDICATORS = {
    "Population": "SP.POP.TOTL",
    "Life_expectancy": "SP.DYN.LE00.IN",
}
FILTER_VALUE = 20000



def get_json(url):
    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
        data = response.json()
    except (requests.exceptions.RequestException, ValueError) as e:
        print("Помилка запиту:", e)
        return None
    if not isinstance(data, list) or len(data) < 2 or not data[1]:
        print("API повернув некоректні дані.")
        return None
    return data[1]



try:
    df = pd.read_csv(INPUT_FILE)
    print("Файл успішно завантажено")
except FileNotFoundError:
    print("Помилка: файл", INPUT_FILE, "не знайдено")
    raise SystemExit


df = df.rename(columns={
    "Country Code": "Code",
    "GDP per capita (current US$)": "GDP_per_capita",
})



for col_name, indicator in EXTRA_INDICATORS.items():
    url = (f"{BASE_URL}/country/all/indicator/{indicator}"
           f"?date={YEAR}&format=json&per_page=500")
    records = get_json(url)
    if records is None:
        raise SystemExit
    values = {item["countryiso3code"]: item["value"] for item in records}
    df[col_name] = df["Code"].map(values)
    print("Додано стовпець", col_name)


countries = get_json(f"{BASE_URL}/country?format=json&per_page=400")
if countries is None:
    raise SystemExit
regions = {c["id"]: c["region"]["value"].strip() for c in countries}
incomes = {c["id"]: c["incomeLevel"]["value"].strip() for c in countries}
df["Region"] = df["Code"].map(regions)
df["Income_level"] = df["Code"].map(incomes)


df = df[df["Region"].notna() & (df["Region"] != "Aggregates")]


df.to_csv(EXTENDED_FILE, index=False, encoding="utf-8-sig")
print("Доповнений набір даних збережено у", EXTENDED_FILE)



print("\nПочаткові дані:")
print(df)

print("\nПерші 3 рядки DataFrame:")
print(df.head(3))

print("\nТипи даних:")
print(df.dtypes)

print("\nРозмір DataFrame (рядки, стовпці):")
print(df.shape)

print("\nОписова статистика:")
print(df.describe())



# Зміна типів даних
df["Year"] = df["Year"].astype(int)
df["Population"] = pd.to_numeric(df["Population"], errors="coerce").astype("Int64")
df["Life_expectancy"] = pd.to_numeric(df["Life_expectancy"], errors="coerce")
df["Region"] = df["Region"].astype("category")
df["Income_level"] = df["Income_level"].astype("category")

print("\nТипи даних після перетворення:")
print(df.dtypes)


df["GDP_total_bln"] = (df["GDP_per_capita"] * df["Population"] / 1e9).round(2)

print("\nDataFrame з новим показником:")
print(df)



filtered_df = df[df["GDP_per_capita"] > FILTER_VALUE]
print(f"\nРезультат фільтрації (GDP_per_capita > {FILTER_VALUE}):")
print(filtered_df)
print("Кількість країн після фільтрації:", len(filtered_df))



sorted_df = df.sort_values(by="GDP_per_capita", ascending=False)
print("\nРезультат сортування за GDP_per_capita (за спаданням):")
print(sorted_df)

print("\nТоп-10 країн за ВВП на душу населення:")
print(sorted_df[["Country", "GDP_per_capita", "Region"]].head(10))



grouped_df = (
    df.groupby("Region", observed=True)
      .agg(
          Countries=("Country", "count"),
          Mean_GDP_per_capita=("GDP_per_capita", "mean"),
          Max_GDP_per_capita=("GDP_per_capita", "max"),
          Min_GDP_per_capita=("GDP_per_capita", "min"),
          Mean_life_expectancy=("Life_expectancy", "mean"),
          Total_GDP_bln=("GDP_total_bln", "sum"),
      )
      .round(2)
      .sort_values("Mean_GDP_per_capita", ascending=False)
      .reset_index()
)
print("\nРезультат групування за регіонами:")
print(grouped_df.to_string())


print("\nКількість унікальних регіонів:", df["Region"].nunique())
print("Кількість унікальних рівнів доходу:", df["Income_level"].nunique())
print("Кількість країн у кожному рівні доходу:")
print(df["Income_level"].value_counts())


grouped_df.to_csv(RESULT_FILE, index=False, encoding="utf-8-sig")
filtered_df.to_csv("gdp_filtered.csv", index=False, encoding="utf-8-sig")
sorted_df.to_csv("gdp_sorted.csv", index=False, encoding="utf-8-sig")
print(f"\nРезультати збережено у {RESULT_FILE}, gdp_filtered.csv, gdp_sorted.csv")
