from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer


DOCS_PATH = Path("docs")
CHROMA_PATH = "chroma_data"
COLLECTION_NAME = "semantic_search"

DEFAULT_CHUNK_SIZE = 500
DEFAULT_CHUNK_OVERLAP = 100

MODEL_NAME = "all-MiniLM-L6-v2"


def load_documents(docs_path=DOCS_PATH):
    """Load text and Markdown documents from the documents directory."""
    documents = []

    for file_path in sorted(docs_path.iterdir()):
        if file_path.suffix.lower() not in {".txt", ".md"}:
            continue

        text = file_path.read_text(encoding="utf-8").strip()

        if text:
            documents.append({
                "source": file_path.name,
                "text": text
            })

    return documents


def chunk_text(text, chunk_size=DEFAULT_CHUNK_SIZE, overlap=DEFAULT_CHUNK_OVERLAP):
    """Split text into overlapping character-based chunks."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")

    if overlap < 0:
        raise ValueError("overlap cannot be negative")

    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


def get_collection():
    """Create or retrieve the persistent ChromaDB collection."""
    client = chromadb.PersistentClient(path=CHROMA_PATH)

    return client.get_or_create_collection(
        name=COLLECTION_NAME
    )


def ingest_documents(
    chunk_size=DEFAULT_CHUNK_SIZE,
    overlap=DEFAULT_CHUNK_OVERLAP
):
    """Load, chunk, embed, and store all documents in ChromaDB."""
    documents = load_documents()

    if not documents:
        return 0

    model = SentenceTransformer(MODEL_NAME)
    collection = get_collection()

    if collection.count() > 0:
        collection.delete(
            ids=collection.get()["ids"]
        )

    all_chunks = []
    all_metadatas = []
    all_ids = []

    chunk_id = 0

    for document in documents:
        chunks = chunk_text(
            document["text"],
            chunk_size=chunk_size,
            overlap=overlap
        )

        for index, chunk in enumerate(chunks):
            all_chunks.append(chunk)

            all_metadatas.append({
                "source": document["source"],
                "chunk_index": index
            })

            all_ids.append(str(chunk_id))
            chunk_id += 1

    embeddings = model.encode(
        all_chunks,
        show_progress_bar=True
    ).tolist()

    collection.add(
        ids=all_ids,
        documents=all_chunks,
        embeddings=embeddings,
        metadatas=all_metadatas
    )

    return len(all_chunks)


if __name__ == "__main__":
    count = ingest_documents()

    print(f"Indexed {count} chunks.")