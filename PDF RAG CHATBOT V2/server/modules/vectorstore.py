from langchain.vectorstores import Chroma

def create_vectorstore(docs, embeddings, persist_dir=None):
    return Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=persist_dir
    )

def load_vectorstore(embeddings, persist_dir):
    return Chroma(
        persist_directory=persist_dir,
        embedding_function=embeddings
    )
