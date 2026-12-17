from pypdf import PdfReader


def extract_text(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text, len(reader.pages)


def extract_pages(pdf_path):

    reader = PdfReader(pdf_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if page_text:
            pages.append({
                "page_number": page_number,
                "text": page_text
            })

    return pages


if __name__ == "__main__":

    pdf_text, total_pages = extract_text("data/sample.pdf")

    print("Total Pages:", total_pages)
    print("Total Characters:", len(pdf_text))
    print("Extracted Text:\n", pdf_text)