Retrieval-Augmented Generation

Retrieval-Augmented Generation, commonly called RAG, is an architecture that combines information retrieval with text generation. Instead of requiring a language model to rely only on information learned during training, a RAG system retrieves relevant external information and provides it to the model as context.

A typical RAG pipeline begins with a collection of documents. The documents are loaded and divided into chunks. Each chunk is converted into an embedding and stored in a vector database.

When a user asks a question, the question is converted into an embedding using the same embedding model. The vector database searches for chunks that are semantically similar to the question.

The retrieved chunks become the context for the language model. The model receives instructions, the retrieved context, and the user's question. It then generates an answer based on the supplied information.

Retrieval quality is one of the most important parts of a RAG system. If the correct information is not retrieved, the language model may not have enough context to provide a useful answer.

Chunking affects retrieval quality. Very small chunks may lose important context, while very large chunks can make retrieval less precise. Chunk size and overlap should therefore be tested rather than selected randomly.

Metadata provides traceability. A retrieved chunk can include the name of the source document and its chunk index. The application can display this information as a citation alongside the generated answer.

RAG can reduce the need to retrain a language model when information changes. Updating the source documents and re-indexing them can provide the system with new information.

RAG does not automatically guarantee that generated answers are correct. A language model can still misunderstand retrieved context or generate information that is not supported by the documents.

Prompt design is another important component. A RAG prompt can instruct the language model to answer only using the retrieved context and to explicitly state when the context does not contain enough information.

Evaluation should examine both retrieval and generation. Retrieval evaluation can measure whether relevant documents are returned. Generation evaluation can examine whether the final answer accurately reflects the retrieved information.

RAG systems can use many different retrieval strategies. Dense vector search uses embeddings, while keyword-based methods can search for exact terms. Hybrid retrieval combines multiple techniques.

A production RAG system may include additional components such as document loaders, text cleaners, chunkers, embedding services, vector databases, rerankers, language models, caching, monitoring, and evaluation systems.

The architecture can be summarized as document ingestion, chunking, embedding, vector storage, query embedding, retrieval, context construction, and answer generation.

Semantic search is therefore a fundamental building block of RAG. Improving the retrieval stage can improve the information available to the language model and can make the overall application more useful and reliable.