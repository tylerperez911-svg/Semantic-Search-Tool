import streamlit as st

from ingest import ingest_documents
from search import (
    get_document_count,
    get_sources,
    search
)


st.set_page_config(
    page_title="Semantic Search",
    page_icon="🔎",
    layout="wide"
)


st.title("🔎 Semantic Search")
st.write(
    "Search the document collection using semantic similarity."
)


with st.sidebar:
    st.header("Search Settings")

    document_count = get_document_count()

    st.metric(
        "Indexed Chunks",
        document_count
    )

    st.divider()

    st.subheader("Indexing")

    chunk_size = st.selectbox(
        "Chunk size",
        [200, 300, 500, 600],
        index=2
    )

    chunk_overlap = st.number_input(
        "Chunk overlap",
        min_value=0,
        max_value=500,
        value=100,
        step=25
    )

    if chunk_overlap >= chunk_size:
        st.warning(
            "Chunk overlap must be smaller than chunk size."
        )

    if st.button(
        "Re-index Documents",
        disabled=chunk_overlap >= chunk_size
    ):
        with st.spinner("Indexing documents..."):
            count = ingest_documents(
                chunk_size=chunk_size,
                overlap=chunk_overlap
            )

        st.success(
            f"Indexed {count} chunks."
        )

        st.rerun()

    st.divider()

    st.subheader("Result Settings")

    result_count = st.slider(
        "Number of results",
        min_value=1,
        max_value=10,
        value=5
    )

    similarity_threshold = st.slider(
        "Similarity threshold",
        min_value=0.0,
        max_value=1.0,
        value=0.0,
        step=0.05
    )

    sources = get_sources()

    selected_sources = st.multiselect(
        "Source files",
        options=sources,
        default=[]
    )


query = st.text_input(
    "Ask a question",
    placeholder="Example: What is a REST API?"
)


if query:
    with st.spinner("Searching..."):
        results = search(
            query=query,
            n_results=result_count,
            similarity_threshold=similarity_threshold,
            source_filter=selected_sources or None
        )

    if not results:
        st.warning(
            "No results matched your query and filters."
        )
    else:
        st.subheader(
            f"Results ({len(results)})"
        )

        for index, result in enumerate(results, start=1):
            st.markdown(
                f"### {index}. {result['relevance']} relevance"
            )

            st.write(result["text"])

            col1, col2, col3 = st.columns(3)

            with col1:
                st.write(
                    f"**Source:** {result['source']}"
                )

            with col2:
                st.write(
                    f"**Similarity:** "
                    f"{result['similarity']:.3f}"
                )

            with col3:
                st.write(
                    f"**Distance:** "
                    f"{result['distance']:.3f}"
                )

            st.caption(
                f"Chunk {result['chunk_index']}"
            )

            st.divider()
else:
    st.info(
        "Enter a question above to search the document collection."
    )