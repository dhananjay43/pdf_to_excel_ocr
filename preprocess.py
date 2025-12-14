import cv2
import os

for file in os.listdir():
    if file.endswith(".png"):
        img = cv2.imread(file, 0)

        # Remove noise + improve contrast
        img = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY)[1]

        cv2.imwrite(f"clean_{file}", img)

print("Preprocessing done")
