"""FastAPI service wrapping the OpenAI chatbot from A_Simple_Chatbot.ipynb.

Requires an OpenAI API key:  export OPENAI_API_KEY=sk-...
Run:  uvicorn app.main:app --reload   then open http://127.0.0.1:8000/docs
"""

from __future__ import annotations

import os

from fastapi import FastAPI, HTTPException

from chatbot.model import DEFAULT_MODEL, MissingAPIKeyError, get_bot

from app.schemas import (
    BatchChatRequest,
    BatchChatResponse,
    ChatRequest,
    ChatResponse,
    HealthResponse,
    ModelInfoResponse,
)

app = FastAPI(
    title="Simple Chatbot API (OpenAI)",
    description=(
        "Chat with an OpenAI model, converted from A_Simple_Chatbot.ipynb. "
        "Set the OPENAI_API_KEY environment variable before calling /predict."
    ),
    version="1.0.0",
)


@app.get("/health", response_model=HealthResponse, tags=["ops"])
def health() -> HealthResponse:
    return HealthResponse(status="ok", api_key_configured=bool(os.getenv("OPENAI_API_KEY")))


@app.get("/model/info", response_model=ModelInfoResponse, tags=["ops"])
def model_info() -> ModelInfoResponse:
    return ModelInfoResponse(
        name="simple-chatbot",
        provider="OpenAI",
        default_model=DEFAULT_MODEL,
        api_key_env="OPENAI_API_KEY",
        note="Thin wrapper over OpenAI Chat Completions; requires your own API key.",
    )


@app.post("/predict", response_model=ChatResponse, tags=["chat"])
@app.post("/chat", response_model=ChatResponse, tags=["chat"])
def predict(req: ChatRequest) -> ChatResponse:
    try:
        result = get_bot().chat(req.message, system=req.system, model=req.model)
    except MissingAPIKeyError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception as exc:  # surface upstream API errors cleanly
        raise HTTPException(status_code=502, detail=f"OpenAI request failed: {exc}")
    return ChatResponse(reply=result.reply, model=result.model)


@app.post("/predict/batch", response_model=BatchChatResponse, tags=["chat"])
def predict_batch(req: BatchChatRequest) -> BatchChatResponse:
    bot = get_bot()
    results = []
    try:
        for msg in req.messages:
            r = bot.chat(msg, system=req.system, model=req.model)
            results.append(ChatResponse(reply=r.reply, model=r.model))
    except MissingAPIKeyError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"OpenAI request failed: {exc}")
    return BatchChatResponse(results=results)


@app.get("/", include_in_schema=False)
def root():
    return {"service": "Simple Chatbot API (OpenAI)", "docs": "/docs"}
