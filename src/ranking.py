import json
import re


# -----------------------------
# Load candidates
# -----------------------------
def load_candidates(file_path):
    candidates = []

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            candidates.append(json.loads(line))

    return candidates


# -----------------------------
# Convert candidate to text
# -----------------------------
def candidate_text(candidate):

    text = ""

    profile = candidate.get("profile", {})

    text += profile.get("headline", "") + " "
    text += profile.get("summary", "") + " "

    # Career history
    for job in candidate.get("career_history", []):
        text += job.get("title", "") + " "
        text += job.get("description", "") + " "

    # Skills
    for skill in candidate.get("skills", []):
        if isinstance(skill, dict):
            text += skill.get("name", "") + " "
        else:
            text += str(skill) + " "

    return text.lower()


# -----------------------------
# Keyword score
# -----------------------------
def keyword_score(text, keywords):

    score = 0

    for word in keywords:
        if re.search(r"\b" + re.escape(word.lower()) + r"\b", text):
            score += 1

    return score


# -----------------------------
# Intelligent score
# -----------------------------
def intelligent_score(candidate):

    text = candidate_text(candidate)

    ai_keywords = [
        "python",
        "llm",
        "nlp",
        "retrieval",
        "ranking",
        "recommendation",
        "embedding",
        "sentence-transformers",
        "milvus",
        "pinecone",
        "faiss",
        "weaviate",
        "qdrant",
        "rag",
        "fine-tuning"
    ]

    score = keyword_score(text, ai_keywords) * 3

    years = candidate.get("profile", {}).get("years_of_experience", 0)

    if isinstance(years, (int, float)):
        if 5 <= years <= 9:
            score += 15
        elif years > 9:
            score += 10
        elif years >= 3:
            score += 5

    return score