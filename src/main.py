from ranking import load_candidates
from ranking import candidate_text
from ranking import intelligent_score

import pandas as pd
import os

# -----------------------
# Load candidates
# -----------------------

candidates = load_candidates("data/candidates.jsonl")

print("Total Candidates:", len(candidates))

scores = []

for candidate in candidates:

    score = intelligent_score(candidate)

    headline = candidate.get("profile", {}).get(
        "headline",
        "No Headline"
    )

    years = candidate.get("profile", {}).get(
        "years_of_experience",
        0
    )

    reasoning = (
        f"{headline}; "
        f"{years} years experience; "
        f"Ranked using AI skills, experience, and profile relevance."
    )

    scores.append({
        "candidate_id": candidate["candidate_id"],
        "score": score,
        "headline": headline,
        "reasoning": reasoning
    })

print("Scoring completed!")

# -----------------------
# Sort Candidates
# -----------------------

scores = sorted(
    scores,
    key=lambda x: x["score"],
    reverse=True
)

# -----------------------
# Create Submission
# -----------------------

submission = []

top_100 = scores[:100]
for rank, row in enumerate(top_100, start=1):

    submission.append({

        "candidate_id": row["candidate_id"],

        "rank": rank,

        "score": round(float(row["score"]), 3),

        "reasoning": row["reasoning"]

    })

df = pd.DataFrame(submission)

os.makedirs("output", exist_ok=True)

csv_path = "output/submission.csv"
xlsx_path = "output/submission.xlsx"

df.to_csv(csv_path, index=False)
df.to_excel(xlsx_path, index=False)

print("\nSubmission files created successfully!")

print("\nSaved Files:")
print(csv_path)
print(xlsx_path)

print("\nTop 10 Candidates\n")

print(df.head(10))