def insert_at():
    A = input("Enter a list: ").split()
    print("Список:", A)
    x = input("Enter new element: ")
    k = int(input("Enter position: "))
    while k < 0 or k > len(A):
        k = int(input("Неправильна позиція. Введіть від 0 до " + str(len(A)) + ": "))
    A.insert(k, x)
    print("Новий список:", A)
    return A

insert_at()
