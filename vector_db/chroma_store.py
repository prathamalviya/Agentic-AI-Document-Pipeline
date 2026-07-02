import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(
    path="vector_db"
)

collection = client.get_or_create_collection(
    "documents"
)

model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

def store_chunks(chunks):
    for i,chunk in enumerate(chunks):
        embedding = model.encode(
            chunk
        )

        collection.add(
            ids=[str(i)],
            documents=[chunk],
            embeddings=[
                embedding.tolist()
            ]
        )