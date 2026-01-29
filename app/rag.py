import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from app.llm import ask_llm

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("data/index.faiss")

with open("data/dataset.json") as f:
    dataset = json.load(f)

def rag_answer(question, history):
    q_emb = model.encode([question])
    _, I = index.search(np.array(q_emb), 3)

    context = "\n".join(dataset[i]["answer"] for i in I[0])
    chat_history = "\n".join(
        f"{m['role']}: {m['content']}" for m in history[-6:]
    )

    prompt = f"""
You are a helpful AI assistant.

Conversation:
{chat_history}

Knowledge:
{context}

Question:
{question}

Answer clearly.
"""
    return ask_llm(prompt)
