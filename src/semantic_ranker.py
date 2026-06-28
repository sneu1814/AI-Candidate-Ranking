from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the embedding model only once
model = SentenceTransformer("all-MiniLM-L6-v2")


def get_embedding(text):
    """
    Convert text into an embedding vector.
    """
    return model.encode(text, convert_to_numpy=True)


def semantic_similarity(text1, text2):
    """
    Compute cosine similarity between two texts.
    """
    emb1 = get_embedding(text1)
    emb2 = get_embedding(text2)

    score = cosine_similarity([emb1], [emb2])[0][0]

    return float(score)