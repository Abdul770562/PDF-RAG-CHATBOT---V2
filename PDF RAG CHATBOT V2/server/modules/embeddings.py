# from langchain.embeddings import HuggingFaceEmbeddings

# def get_embeddings():
#     return HuggingFaceEmbeddings(
#         model_name="sentence-transformers/all-MiniLM-L6-v2"
#     )




# from langchain_community.embeddings import HuggingFaceEmbeddings

# def get_embeddings():
#     return HuggingFaceEmbeddings(
#         model_name="BAAI/bge-base-en-v1.5",
#         encode_kwargs={"normalize_embeddings": True}
#     )





# from langchain_community.embeddings import HuggingFaceEmbeddings

# class E5Embeddings(HuggingFaceEmbeddings):
#     def embed_documents(self, texts):
#         texts = [f"passage: {t}" for t in texts]
#         return super().embed_documents(texts)

#     def embed_query(self, text):
#         return super().embed_query(f"query: {text}")

# def get_embeddings():
#     return E5Embeddings(
#         model_name="intfloat/e5-base-v2"
#     )






# from langchain_community.embeddings import HuggingFaceEmbeddings

# def get_embeddings():
#     return HuggingFaceEmbeddings(
#         model_name="sentence-transformers/all-mpnet-base-v2"
#     )



# from langchain_community.embeddings import HuggingFaceEmbeddings

# def get_embeddings():
#     return HuggingFaceEmbeddings(
#         model_name="thenlper/gte-base"
#     )


