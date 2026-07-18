import chromadb

from app.core.config import settings
from app.kag.embedder import embed


class VectorRepository:

    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=settings.CHROMA_PATH
        )

        self.collection = self.client.get_or_create_collection(
            settings.CHROMA_COLLECTION
        )

    def add_document(self, doc_id: str, text: str):
        self.collection.upsert(
            ids=[doc_id],
            documents=[text],
            embeddings=[embed(text)]
        )

    def search(self, query: str, top_k: int = 3):
        result = self.collection.query(
            query_embeddings=[embed(query)],
            n_results=top_k
        )

        documents = result.get("documents")

        if not documents:
            return []

        return documents[0]


vector_repository = VectorRepository()
