from langchain_text_splitters import RecursiveCharacterTextSplitter
from fastembed import TextEmbedding


def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)


class FastEmbedAdapter:
    def __init__(self):
        self.model = TextEmbedding(
            model_name="BAAI/bge-small-en-v1.5"
        )

    def embed_documents(self, texts):
        return [v.tolist() for v in self.model.embed(texts)]

    def embed_query(self, text):
        return self.embed_documents([text])[0]


def get_embeddings():
    return FastEmbedAdapter()
def build_index(docs, persist_directory="./chroma_db"):
    from langchain_chroma import Chroma

    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=persist_directory
    )

    # Add documents only if the database is empty
    if not store.get(limit=1)["ids"]:
        chunks = split_docs(docs)
        store.add_documents(chunks)

    return store


def get_retriever(k=4, search_type="similarity"):
    from studybuddy.loaders import load_all

    store = build_index(load_all("data"))

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )