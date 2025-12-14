from pdf2image import convert_from_path
import pytesseract
import cv2
import pandas as pd
from PIL import Image
import os
import uuid

pytesseract.pytesseract.tesseract_cmd = "/usr/bin/tesseract"

def pdf_to_excel(pdf_path):
    images = convert_from_path(pdf_path, dpi=300)

    rows = []

    for img in images:
        img_path = f"/tmp/{uuid.uuid4()}.png"
        img.save(img_path)

        image = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        image = cv2.threshold(image, 150, 255, cv2.THRESH_BINARY)[1]

        text = pytesseract.image_to_string(image, config="--psm 6")

        for line in text.split("\n"):
            if line.strip():
                rows.append(line.split())

    df = pd.DataFrame(rows)
    output_path = f"/tmp/{uuid.uuid4()}.xlsx"
    df.to_excel(output_path, index=False)

    return output_path
