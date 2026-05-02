from fastapi import FastAPI
from pydantic import BaseModel

from rag_pipeline import (
    load_documents,
    create_vectorstore,
    build_chain
)

app = FastAPI()

# Store chains per session
chains = {}

class LoadRequest(BaseModel):
    session_id: str
    source: str  # pdf path or URL


class ChatRequest(BaseModel):
    session_id: str
    question: str


@app.post("/load")
def load_data(req: LoadRequest):
    docs = load_documents(req.source)
    vectorstore = create_vectorstore(docs)

    chain = build_chain(vectorstore)
    chains[req.session_id] = chain

    return {"status": "Data loaded successfully"}


@app.post("/chat")
def chat(req: ChatRequest):
    chain = chains.get(req.session_id)

    if not chain:
        return {"error": "Session not initialized. Load data first."}

    response = chain.invoke(
        {"input": req.question},
        config={"configurable": {"session_id": req.session_id}}
    )

    return {"answer": response["answer"]}