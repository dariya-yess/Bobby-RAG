import chromadb
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_PATH))

collection = client.get_or_create_collection(
    name="bobby_career",
    metadata={"hnsw:space": "cosine"}
)

if __name__ == "__main__":
    print("Database connected successfully!")
    print("Collection:", collection.name)
    print("Documents:", collection.count())

