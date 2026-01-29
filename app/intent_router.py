import json
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("data/intents.json") as f:
    INTENTS = json.load(f)

intent_vectors = {
    intent: model.encode(phrases)
    for intent, phrases in INTENTS.items()
}

def detect_intent(text):
    vec = model.encode([text])[0]
    best, score = "llm", 0

    for intent, vectors in intent_vectors.items():
        s = np.dot(vectors, vec).max()
        if s > score:
            best, score = intent, s

    return best if score > 0.45 else "llm"
