from PIL import Image, ImageDraw, ImageFont

otkritki = {"Новый год": "НГ.jpg",
            "День рождения": "др.jpg",
            "Пасха": "пасха.jpg"}

prazdnik = input("Какой сейчас праздник? ")
name = input("Кого поздравляем? ")

if prazdnik in otkritki:
    img = Image.open(otkritki[prazdnik])
    draw = ImageDraw.Draw(img)

    text = f"{name}, поздравляю!"

    font = ImageFont.truetype("arial.ttf", 40)

    draw.text((img.width // 2 - 50, 25), text, font = font, fill = "black")

    draw.text((img.width // 2 - 52, 25), text, font = font, fill="red")

    img.save("поздравление.png")
    img.show()
else:
    print("Открытка не найдена")