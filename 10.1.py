from PIL import Image

img = Image.open("НГ.jpg")

crop_image = img.crop((100, 150, 500, 1000))
crop_image.save("new_НГ.jpg")

crop_image.show()