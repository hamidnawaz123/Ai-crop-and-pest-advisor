"""
ingest.py
Loads the built-in agriculture knowledge base into ChromaDB.
Run once: python ingest.py
"""
import chromadb
from chromadb.utils import embedding_functions
from knowledge_base import KNOWLEDGE_BASE

CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "agriculture_knowledge"
EMBED_MODEL = "all-MiniLM-L6-v2"


def ingest():
    print("⚙️  Initialising ChromaDB ...")
    client = chromadb.PersistentClient(path=CHROMA_PATH)

    # Use same sentence-transformer model as your ENA chatbot
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBED_MODEL
    )

    # Delete existing collection if re-ingesting
    try:
        client.delete_collection(COLLECTION_NAME)
        print("   Deleted old collection.")
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"},
    )

    documents, ids, metadatas = [], [], []

    for entry in KNOWLEDGE_BASE:
        # Main content chunk
        text = f"{entry['title']}\n\n{entry['content']}"
        documents.append(text)
        ids.append(entry["id"])
        metadatas.append(
            {
                "title": entry["title"],
                "category": entry["category"],
                "crops": ", ".join(entry["crops"]),
                "source": entry["source"],
            }
        )

    collection.add(documents=documents, ids=ids, metadatas=metadatas)
    print(f"✅  Ingested {len(documents)} knowledge chunks into ChromaDB.")
    print(f"   Collection: '{COLLECTION_NAME}'  |  Path: {CHROMA_PATH}")


if __name__ == "__main__":
    ingest()
