# Semantic Search

A semantic search application built with Python, ChromaDB, Sentence Transformers, and Streamlit.

## Project Overview

This project loads technical documents, splits them into overlapping chunks, converts the chunks into embeddings, and stores them in ChromaDB. Users can then search the documents using natural-language questions and retrieve ranked results based on semantic similarity.

## Project Structure

```text
semantic-search/
├── app.py
├── ingest.py
├── search.py
├── evaluate.py
├── requirements.txt
├── README.md
├── chroma_data/
└── docs/
    ├── doc1.txt
    ├── doc2.md
    ├── doc3.txt
    ├── doc4.md
    ├── doc5.txt
    ├── doc6.md
    ├── doc7.txt
    └── doc8.md
```

* `ingest.py` — Loads documents, chunks text, creates embeddings, and stores them in ChromaDB.
* `search.py` — Performs semantic searches and returns ranked results with similarity scores.
* `evaluate.py` — Provides precision and recall evaluation functions.
* `app.py` — Provides the Streamlit search interface.
* `docs/` — Contains the eight source documents.
* `chroma_data/` — Persistent ChromaDB storage.

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Index the documents:

```powershell
python ingest.py
```

The default configuration uses:

* 500-character chunks
* 100-character overlap
* `all-MiniLM-L6-v2` embeddings

Launch the Streamlit application:

```powershell
streamlit run app.py
```

## Architecture

```text
Documents
    ↓
Chunking
    ↓
Embeddings
    ↓
ChromaDB
    ↓
Semantic Search
    ↓
Streamlit Results
```

Each document is divided into overlapping chunks. Sentence Transformers converts each chunk into an embedding, which is stored in ChromaDB along with source and chunk metadata.

When a user searches, the query is converted into an embedding and compared with the stored embeddings. The application returns the most similar chunks along with their source, similarity score, and relevance indicator.

## Search Features

The search system supports:

* Configurable number of results
* Similarity thresholds
* Source document filtering
* Empty-query handling
* Relevance indicators
* Similarity and distance scores

Example:

```python
import search

results = search.search(
    "How do REST APIs work?",
    n_results=3
)
```

## Chunking Experiment

Two chunk sizes were tested using the same eight documents, embedding model, overlap, and five test queries.

| Configuration                | Chunks |
| ---------------------------- | -----: |
| 500 characters / 100 overlap |     63 |
| 200 characters / 100 overlap |    240 |

The five test queries were:

1. How do REST APIs work?
2. What is a Python dictionary?
3. How do databases store information?
4. What are embeddings used for in AI?
5. What is semantic search?

The 500-character configuration performed better for the REST API and Python dictionary queries. The 200-character configuration produced stronger top results for the database, embeddings, and semantic search queries.

Overall, the 200-character configuration performed slightly better across the five queries based on top-result similarity and relevance.

Smaller chunks can provide more focused results, while larger chunks preserve more surrounding context. The experiment demonstrated the tradeoff between focused retrieval and maintaining context.

## Evaluation

`evaluate.py` provides precision and recall evaluation functions that can be used to measure retrieval quality.

## Future Improvements

Possible improvements include:

* Testing additional chunk sizes and overlap values
* Testing different embedding models
* Adding more documents
* Adding reranking
* Adding LLM-based answer generation
* Expanding automated evaluation

## Conclusion

This project demonstrates a complete semantic search pipeline using document ingestion, chunking, embeddings, vector storage, similarity retrieval, evaluation, and a Streamlit interface.
