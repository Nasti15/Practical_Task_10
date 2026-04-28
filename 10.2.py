from PIL import Image

prazdnik = {"Новый год": "НГ.jpg",
            "День рождения": "др.jpg",
            "Пасха": "пасха.jpg"}

otkr = input("Введите праздник: ")

if otkr in prazdnik:
    img = Image.open(prazdnik[otkr])
    img.show()
else:
    print("Нет такой открытки")