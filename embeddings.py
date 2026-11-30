from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def create_embedding(text):
    return model.encode(
        text,
        normalize_embeddings=True
    ).tolist()


if __name__ == "__main__":
    text = "Investment banking internships in London"
    vector = create_embedding(text)

    print("Embedding created successfully!")
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])

