

from pypdf import PdfReader


def extract_resume_text(uploaded_file):
    """
    Extract text from all pages of an uploaded PDF resume.
    Handles empty pages and basic PDF extraction errors.
    """

    try:
        pdf_reader = PdfReader(uploaded_file)

        resume_text = []

        for page_number, page in enumerate(pdf_reader.pages, start=1):

            try:
                page_text = page.extract_text(
                    extraction_mode="layout"
                )

                if page_text and page_text.strip():
                    resume_text.append(page_text)

            except Exception as error:
                print(
                    f"Could not extract page {page_number}: {error}"
                )

        extracted_text = "\n".join(resume_text)

        # Normalize common PDF characters
        extracted_text = extracted_text.replace("ﬁ", "fi")
        extracted_text = extracted_text.replace("ﬂ", "fl")
        extracted_text = extracted_text.replace("\u00a0", " ")

        return extracted_text.strip()

    except Exception as error:
        raise ValueError(
            f"Unable to read this PDF resume: {error}"
        )
