import pytesseract
import pandas as pd
from PIL import Image
from config import pytesseract

all_text = []

for i in range(1, 5):  # change based on pages
    img = Image.open(f"clean_page_{i}.png")
    text = pytesseract.image_to_string(
        img,
        config="--psm 6"
    )
    all_text.append(text)

with open("output.txt", "w") as f:
    f.write("\n".join(all_text))

print("OCR completed")
