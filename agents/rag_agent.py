from vector_db.chroma_store import (
    collection,
    model
)

class RAGAgent:
    def retrieve(self,query):
        query_embedding = model.encode(
            query
        )

        results = collection.query(
            query_embeddings=[
                query_embedding.tolist()
            ],
            n_results=5
        )
        return results