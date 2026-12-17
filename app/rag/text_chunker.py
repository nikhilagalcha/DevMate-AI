from typing import List, Dict


def chunk_documents(
    documents: List[Dict],
    chunk_size: int = 500,
    chunk_overlap: int = 100
):
    """
    Split extracted document text into smaller chunks.

    chunk_size: Maximum approximate number of words per chunk.
    chunk_overlap: Number of overlapping words between chunks.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be non-negative and smaller than chunk_size."
        )

    all_chunks = []

    for document in documents:
        text = document["content"]
        metadata = document["metadata"]

        words = text.split()
        start = 0

        while start < len(words):
            end = start + chunk_size
            chunk_words = words[start:end]

            chunk_text = " ".join(chunk_words)

            all_chunks.append({
                "content": chunk_text,
                "metadata": {
                    **metadata,
                    "chunk_number": len(all_chunks) + 1
                }
            })

            if end >= len(words):
                break

            start = end - chunk_overlap

    return all_chunks