import chromadb
from sentence_transformers import SentenceTransformer


CHROMA_PATH = "chroma_data"
COLLECTION_NAME = "semantic_search"
MODEL_NAME = "all-MiniLM-L6-v2"


model = SentenceTransformer(MODEL_NAME)


def get_collection():
    """Return the persistent ChromaDB collection."""
    client = chromadb.PersistentClient(path=CHROMA_PATH)

    return client.get_or_create_collection(
        name=COLLECTION_NAME
    )


def search(
    query,
    n_results=5,
    similarity_threshold=0.0,
    source_filter=None
):
    """Search ChromaDB and return ranked semantic search results."""
    query = query.strip()

    if not query:
        return []

    collection = get_collection()

    if collection.count() == 0:
        return []

    query_embedding = model.encode(
        [query]
    ).tolist()

    requested_results = min(
        n_results,
        collection.count()
    )

    where_filter = None

    if source_filter:
        where_filter = {
            "source": {
                "$in": source_filter
            }
        }

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=requested_results,
        where=where_filter
    )

    formatted_results = []

    documents = results.get("documents", [[]])[0]
    distances = results.get("distances", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    for document, distance, metadata in zip(
        documents,
        distances,
        metadatas
    ):
        similarity = 1 - distance

        if similarity < similarity_threshold:
            continue

        formatted_results.append({
            "text": document,
            "source": metadata["source"],
            "chunk_index": metadata["chunk_index"],
            "distance": distance,
            "similarity": similarity,
            "relevance": get_relevance_label(similarity)
        })

    return formatted_results


def get_relevance_label(similarity):
    """Convert similarity score into a human-readable relevance label."""
    if similarity >= 0.75:
        return "High"

    if similarity >= 0.50:
        return "Medium"

    return "Low"


def get_sources():
    """Return a sorted list of available source documents."""
    collection = get_collection()

    if collection.count() == 0:
        return []

    results = collection.get()

    sources = {
        metadata["source"]
        for metadata in results["metadatas"]
    }

    return sorted(sources)


def get_document_count():
    """Return the number of indexed chunks."""
    return get_collection().count()