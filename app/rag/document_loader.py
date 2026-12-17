
from pathlib import Path
from pypdf import PdfReader


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# PDF documents directory
DOCUMENTS_DIR = BASE_DIR / "data" / "documents"


def load_pdf(file_path: str | Path):

    file_path = Path(file_path)

    if not file_path.is_absolute():
        file_path = BASE_DIR / file_path

    if not file_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    reader = PdfReader(str(file_path))

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():

            documents.append({
                "content": text,
                "metadata": {
                    "source": file_path.name,
                    "page": page_number
                }
            })

    if not documents:
        raise ValueError(
            "No readable text found in the PDF."
        )

    return documents


def load_all_pdfs():

    if not DOCUMENTS_DIR.exists():
        raise FileNotFoundError(
            f"Documents folder not found: {DOCUMENTS_DIR}"
        )

    all_documents = []

    pdf_files = list(DOCUMENTS_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            "No PDF files found in data/documents."
        )

    for pdf_file in pdf_files:

        documents = load_pdf(pdf_file)

        all_documents.extend(documents)

    return all_documents
