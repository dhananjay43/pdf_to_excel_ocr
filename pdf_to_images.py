from pdf2image import convert_from_path

pdf_path = "financials.pdf"
images = convert_from_path(pdf_path, dpi=300)

for i, img in enumerate(images):
    img.save(f"page_{i+1}.png", "PNG")

print("PDF converted to images")
