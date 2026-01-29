import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("data/dataset.json") as f:
    data = json.load(f)

texts = [
    f"{item['topic']} | {item['level']} | {item['question']}"
    for item in data
]

embeddings = model.encode(texts)

index = faiss.IndexFlatL2(len(embeddings[0]))
index.add(np.array(embeddings))

faiss.write_index(index, "data/index.faiss")
print("FAISS index created")
