
import chromadb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

CHROMA_DIR = BASE_DIR / "data" / "chroma_db"

# Create persistent ChromaDB client
client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)

# Create or reuse collection
collection = client.get_or_create_collection(
    name="devmate_knowledge",
    metadata={"hnsw:space": "cosine"}
)

def store_embeddings(embedded_documents):
    """
    Store document chunks and their embeddings in ChromaDB.
    """

    if not embedded_documents:
        raise ValueError("No embedded documents provided.")

    ids = []
    documents = []
    metadatas = []
    embeddings = []

    for index, item in enumerate(embedded_documents):
        ids.append(
            f"{item['metadata']['source']}_"
            f"page_{item['metadata']['page']}_"
            f"chunk_{item['metadata']['chunk_number']}"
        )

        documents.append(item["content"])
        metadatas.append(item["metadata"])
        embeddings.append(item["embedding"])

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )

    return {
        "status": "success",
        "stored_documents": len(ids),
        "collection_name": collection.name
    }

def get_collection_info():
    return {
        "collection_name": collection.name,
        "total_documents": collection.count()
    }