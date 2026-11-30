import json
from pathlib import Path
from database import collection
from embeddings import create_embedding

DATA_PATH = Path(__file__).resolve().parent / "data" / "career_dataset.json"

with open(DATA_PATH, encoding="utf-8") as file:
    records = json.load(file)

for record in records:
    text = record["title"] + "\n" + record["content"]

    vector = create_embedding(text)

    collection.upsert(
        ids=[record["id"]],
        documents=[text],
        embeddings=[vector],
        metadatas=[{
            "category": record["category"],
            "title": record["title"],
            "source": record["source"]
        }]
    )

    print("Uploaded:", record["title"])

print("\nData ingestion completed!")
print("Total documents:", collection.count())
