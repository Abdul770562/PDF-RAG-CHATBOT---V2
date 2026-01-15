def merge_retrievers(base_vs, user_vs=None, k=4):
    def retrieve(query):
        base_docs = base_vs.similarity_search(query, k=k)

        if user_vs:
            user_docs = user_vs.similarity_search(query, k=k)
            return base_docs + user_docs

        return base_docs

    return retrieve
