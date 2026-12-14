# Экспериментальный модуль обработки изображений (Grayscale)
from PIL import Image, ImageOps

def invert_grayscale(image_path):
    img = Image.open(image_path).convert("L")
    return ImageOps.invert(img)
