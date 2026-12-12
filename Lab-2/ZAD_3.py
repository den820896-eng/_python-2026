def vowels_consonants():
    text = input("Enter a text: ").lower()
    vowels = {'a', 'e', 'i', 'o', 'u', 'y'}
    letters = set('abcdefghijklmnopqrstuvwxyz')
    consonants = letters - vowels

    # множина не зберігає повтори, тому рахуємо через список
    L = list(text)
    v = 0
    c = 0
    for ch in L:
        if ch in vowels:
            v += 1
        elif ch in consonants:
            c += 1

    print("Голосні в тексті:", set(L) & vowels)
    print("Приголосні в тексті:", set(L) & consonants)
    print("Голосних:", v, " Приголосних:", c)
    if v > c:
        print("Голосних більше")
    elif c > v:
        print("Приголосних більше")
    else:
        print("Порівну")
    return

vowels_consonants()
