from fastapi import FastAPI
from pydantic import BaseModel
from app.intent_router import detect_intent
from app.rag import rag_answer

app = FastAPI()

class ChatRequest(BaseModel):
    message: str
    history: list

@app.post("/chat")
def chat(req: ChatRequest):
    intent = detect_intent(req.message)

    if intent == "greeting":
        return {"response": "Hello 👋 How can I help you?"}
    if intent == "goodbye":
        return {"response": "Bye! Keep learning 🚀"}
    if intent == "skills":
        return {"response": "I help with Data Science, ML, and career guidance."}
    if intent == "career":
        return {"response": "Build projects, learn ML, practice interviews consistently."}

    return {"response": rag_answer(req.message, req.history)}
