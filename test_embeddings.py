
from app.rag.document_loader import load_all_pdfs
from app.rag.text_chunker import chunk_documents
from app.rag.embedding_service import generate_embeddings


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

    print("\nEmbedding generation successful!")
    print("Total embedded documents:", len(embedded_documents))

    first_embedding = embedded_documents[0]["embedding"]

    print("Embedding dimensions:", len(first_embedding))
    print("First 10 embedding values:", first_embedding[:10])

    print("\nFirst document metadata:")
    print(embedded_documents[0]["metadata"])


if __name__ == "__main__":
    main()
