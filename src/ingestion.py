"""
Data ingestion pipeline: loads lecture MDs, chunks them using header-based
splitting, embeds via sentence-transformers, and stores in ChromaDB.
"""
import os
import re
from pathlib import Path
from typing import Optional

from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

from src.config import (
    SWR_SLIDES_MD,
    SWR_TRANSCRIPTIONS,
    VECTORSTORE_DIR,
    EMBEDDING_MODEL,
    CHROMA_COLLECTION_LECTURES,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)


def _extract_lecture_number(filepath: Path) -> str:
    """Extract lecture number from filename like 'lecture_05.md'."""
    match = re.search(r"lecture_(\d+)", filepath.stem)
    return match.group(1) if match else "unknown"


def _extract_title(content: str) -> str:
    """Extract the first H1 title from markdown content."""
    match = re.match(r"^#\s+(.+)", content, re.MULTILINE)
    return match.group(1).strip() if match else "Untitled"


def load_markdown_files(directory: Path, source_type: str) -> list[Document]:
    """
    Load all .md files from a directory and return LangChain Documents
    with metadata.
    """
    documents = []
    if not directory.exists():
        print(f"Warning: Directory {directory} does not exist.")
        return documents

    for filepath in sorted(directory.glob("*.md")):
        content = filepath.read_text(encoding="utf-8")
        lecture_num = _extract_lecture_number(filepath)
        title = _extract_title(content)

        doc = Document(
            page_content=content,
            metadata={
                "source_file": filepath.name,
                "source_type": source_type,  # "slides" or "transcription"
                "lecture_number": lecture_num,
                "title": title,
                "module": "Software Safety and Reliability",
            },
        )
        documents.append(doc)

    print(f"Loaded {len(documents)} files from {directory} ({source_type})")
    return documents


def chunk_documents(documents: list[Document]) -> list[Document]:
    """
    Split documents using markdown header-based splitting, then apply
    recursive character splitting for chunks that are still too large.
    """
    # Stage 1: Split on markdown headers to preserve semantic sections
    headers_to_split_on = [
        ("#", "h1_title"),
        ("##", "section"),
        ("###", "subsection"),
    ]
    md_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=headers_to_split_on,
        strip_headers=False,
    )

    # Stage 2: Further split large chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    all_chunks = []
    for doc in documents:
        # First pass: header-based splitting
        md_chunks = md_splitter.split_text(doc.page_content)

        for chunk in md_chunks:
            # Merge original document metadata with header metadata
            merged_metadata = {**doc.metadata, **chunk.metadata}

            # Second pass: size-based splitting if needed
            if len(chunk.page_content) > CHUNK_SIZE:
                sub_chunks = text_splitter.split_text(chunk.page_content)
                for i, sub_text in enumerate(sub_chunks):
                    all_chunks.append(
                        Document(
                            page_content=sub_text,
                            metadata={
                                **merged_metadata,
                                "chunk_part": i,
                            },
                        )
                    )
            else:
                all_chunks.append(
                    Document(
                        page_content=chunk.page_content,
                        metadata=merged_metadata,
                    )
                )

    print(f"Created {len(all_chunks)} chunks from {len(documents)} documents")
    return all_chunks


def get_embedding_function():
    """Create and return the embedding function."""
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def create_vectorstore(
    chunks: list[Document],
    collection_name: str = CHROMA_COLLECTION_LECTURES,
    persist_directory: Optional[Path] = None,
) -> Chroma:
    """
    Embed document chunks and store in ChromaDB.
    """
    if persist_directory is None:
        persist_directory = VECTORSTORE_DIR

    embedding_fn = get_embedding_function()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_fn,
        collection_name=collection_name,
        persist_directory=str(persist_directory),
    )

    print(
        f"ChromaDB collection '{collection_name}' created with "
        f"{len(chunks)} documents at {persist_directory}"
    )
    return vectorstore


def load_vectorstore(
    collection_name: str = CHROMA_COLLECTION_LECTURES,
    persist_directory: Optional[Path] = None,
) -> Chroma:
    """Load an existing ChromaDB vectorstore."""
    if persist_directory is None:
        persist_directory = VECTORSTORE_DIR

    embedding_fn = get_embedding_function()

    return Chroma(
        collection_name=collection_name,
        embedding_function=embedding_fn,
        persist_directory=str(persist_directory),
    )


def get_retriever(top_k: int = 5, collection_name: str = CHROMA_COLLECTION_LECTURES):
    """Get a retriever from the existing vectorstore."""
    vectorstore = load_vectorstore(collection_name=collection_name)
    return vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": top_k},
    )


def ingest_all():
    """
    Main ingestion function: loads all lecture materials, chunks them,
    embeds, and stores in ChromaDB.
    """
    print("=" * 60)
    print("INGESTION PIPELINE — Software Safety & Reliability")
    print("=" * 60)

    # Load all MD files
    slide_docs = load_markdown_files(SWR_SLIDES_MD, source_type="slides")
    transcript_docs = load_markdown_files(SWR_TRANSCRIPTIONS, source_type="transcription")
    all_docs = slide_docs + transcript_docs

    if not all_docs:
        print("ERROR: No documents found. Check paths.")
        return

    # Chunk documents
    chunks = chunk_documents(all_docs)

    # Create vectorstore
    vectorstore = create_vectorstore(chunks)

    # Quick validation
    print("\n--- Validation ---")
    test_query = "fault tolerance architecture"
    results = vectorstore.similarity_search(test_query, k=3)
    print(f"Query: '{test_query}'")
    for i, r in enumerate(results):
        print(
            f"  [{i+1}] Lecture {r.metadata.get('lecture_number', '?')} "
            f"({r.metadata.get('source_type', '?')}): "
            f"{r.page_content[:100]}..."
        )

    print("\nIngestion complete.")
    return vectorstore


if __name__ == "__main__":
    ingest_all()
