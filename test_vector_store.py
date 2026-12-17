
from app.rag.document_loader import load_all_pdfs
from app.rag.text_chunker import chunk_documents
from app.rag.embedding_service import generate_embeddings
from app.rag.vector_store import (
    store_embeddings,
    get_collection_info
)

def main():
    print("Loading PDF documents...")

    documents = load_all_pdfs()
    print("Total pages:", len(documents))

    print("\nCreating chunks...")

    chunks = chunk_documents(
        documents,
        chunk_size=500,
        chunk_overlap=100
    )

    print("Total chunks:", len(chunks))

    print("\nGenerating embeddings...")

    embedded_documents = generate_embeddings(chunks)

    print("\nStoring embeddings in ChromaDB...")

    result = store_embeddings(embedded_documents)

    print("\nStorage result:")
    print(result)

    print("\nChromaDB collection information:")
    print(get_collection_info())

if __name__ == "__main__":
    main()