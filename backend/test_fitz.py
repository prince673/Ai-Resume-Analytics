import fitz
import os

PDF_PATH = "test_resume.pdf"

def test_fitz():
    if not os.path.exists(PDF_PATH):
        print(f"File {PDF_PATH} does not exist.")
        return

    print(f"Opening {PDF_PATH} with fitz...")
    try:
        if os.path.getsize(PDF_PATH) == 0:
            print("Error: File is empty.")
            return

        with fitz.open(PDF_PATH) as doc:
            print(f"Page count: {doc.page_count}")
            text = ""
            for page in doc:
                text += page.get_text()
            print("--- Text Content ---")
            print(text)
            print("--------------------")
    except Exception as e:
        print(f"Fitz Failed: {e}")

if __name__ == "__main__":
    test_fitz()
