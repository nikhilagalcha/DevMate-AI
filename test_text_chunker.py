from app.rag.document_loader import load_all_pdfs
from app.rag.text_chunker import chunk_documents


def main():
    print("Loading PDF documents...")

    documents = load_all_pdfs()

    print("Total pages loaded:", len(documents))

    print("\nCreating text chunks...")

    chunks = chunk_documents(
        documents,
        chunk_size=500,
        chunk_overlap=100
    )

    print("\nChunking successful!")
    print("Total chunks created:", len(chunks))

    for index, chunk in enumerate(chunks[:5], start=1):
        print("\n----------------------------")
        print("Chunk:", index)
        print("Source:", chunk["metadata"]["source"])
        print("Page:", chunk["metadata"]["page"])
        print("Text:")
        print(chunk["content"][:300])


if __name__ == "__main__":
    main()