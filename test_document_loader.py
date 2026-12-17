
from app.rag.document_loader import load_all_pdfs


def main():

    print("Starting PDF document loading...")

    documents = load_all_pdfs()

    print("\nPDF loading successful!")

    print("Total pages extracted:", len(documents))

    for document in documents[:3]:

        print("\nSource:", document["metadata"]["source"])

        print("Page:", document["metadata"]["page"])

        print("Extracted text:")

        print(document["content"][:300])


if __name__ == "__main__":
    main()
