import pdfplumber


def extract_text_from_pdf(file_path_or_obj):
    """
    Opens a PDF file and extracts all visible text contents page by page.
    """
    extracted_text = ""
    try:
        with pdfplumber.open(file_path_or_obj) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    extracted_text += text + "\n"

        return extracted_text.strip()
    except Exception as e:
        # For now, print the execution exception to console logs
        print(f"Error processing PDF extraction: {str(e)}")
        return ""