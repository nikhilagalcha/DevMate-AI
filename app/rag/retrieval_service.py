
from app.rag.embedding_service import get_embedding_model
from app.rag.vector_store import collection


def search_documents(query: str, top_k: int = 3):
    """
    Search ChromaDB for documents relevant to a question.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    total_documents = collection.count()

    if total_documents == 0:
        return []

    model = get_embedding_model()

    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_documents),
        include=["documents", "metadatas", "distances"]
    )

    retrieved_documents = []

    for index, content in enumerate(results["documents"][0]):
        retrieved_documents.append({
            "content": content,
            "metadata": results["metadatas"][0][index],
            "distance": results["distances"][0][index]
        })

    return retrieved_documents
