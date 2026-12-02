Vector Databases

A vector database is a database designed to store and search numerical vectors. Vectors can represent text, images, audio, or other types of information after they have been processed by an embedding model.

Traditional databases are generally optimized for exact matches, filtering, and structured queries. Vector databases are optimized for similarity searches in high-dimensional vector spaces.

ChromaDB is a vector database commonly used in Python artificial intelligence projects. It can store documents, embeddings, identifiers, and metadata together in collections.

A collection in ChromaDB contains related records. Each record can have an ID, document text, metadata, and an embedding. The database can generate embeddings automatically when an embedding function is configured.

Persistent storage allows a vector database to retain data after a Python process exits. ChromaDB can use a persistent directory so that indexed documents remain available between application runs.

Metadata provides additional information about each stored vector. In a document search application, metadata might include the original filename, document type, chunk index, or category.

Similarity search begins with a query. The query is converted into an embedding vector. The vector database compares the query vector with stored vectors and returns the closest matches.

Distance scores indicate how close a stored vector is to a query vector. Depending on the distance function and database configuration, lower distance can indicate greater similarity.

A search system can request a specific number of results. For example, n_results=5 asks the vector database for the five closest matches.

A similarity threshold can be used to prevent weak matches from being displayed. Results that do not meet the application's relevance requirement can be discarded.

Vector databases can store large numbers of embeddings. Specialized indexing algorithms make it possible to search many vectors more efficiently than comparing every vector directly.

Metadata filtering allows applications to restrict searches to particular categories or source files. For example, a user could search only documents related to FastAPI.

Vector databases are often used as the retrieval component of a retrieval-augmented generation system. The database retrieves relevant context, and a language model uses that context to generate an answer.

A reliable vector search application should preserve a relationship between each embedding and its original source. This makes it possible to display citations and allows users to understand where a search result came from.

Re-indexing is the process of rebuilding the vector collection from the source documents. Re-indexing may be necessary when documents change or when the application uses a different chunking strategy.

The quality of a vector search system depends on several factors, including the embedding model, chunking strategy, metadata, distance function, and quality of the source documents.