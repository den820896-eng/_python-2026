z = input("Введіть речення (не менше 7 слів): ")
while len(z.split()) < 7:
    z = input("Речення закоротке. Введіть ще раз: ")

words = z.split()
count = 0
for w in words:
    w = w.strip(".,!?;:\"'()-«»").lower()
    if w.startswith("н"):
        count += 1

print("Кількість слів на літеру «н»:", count)
