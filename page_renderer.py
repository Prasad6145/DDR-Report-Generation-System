import fitz
import os


def save_pages_as_images(pdf_path, output_folder):

    os.makedirs(output_folder, exist_ok=True)

    doc = fitz.open(pdf_path)

    saved_pages = []

    for page_num in range(len(doc)):

        page = doc[page_num]

        pix = page.get_pixmap(
            matrix=fitz.Matrix(2, 2)
        )

        image_path = os.path.join(
            output_folder,
            f"page_{page_num+1}.png"
        )

        pix.save(image_path)

        saved_pages.append({
            "page": page_num + 1,
            "path": image_path
        })

    return saved_pages