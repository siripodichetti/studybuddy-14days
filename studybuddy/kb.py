from langchain_text_splitters import RecursiveCharacterTextSplitter
from fastembed import TextEmbedding


def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)


def get_embeddings():
    return TextEmbedding()