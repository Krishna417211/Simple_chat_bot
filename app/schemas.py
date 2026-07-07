"""Pydantic request/response models for the chatbot API."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=8000, description="User message")
    system: str = Field("You are a helpful assistant.", max_length=4000, description="System prompt")
    model: str | None = Field(None, description="Override the OpenAI model (default from OPENAI_MODEL env)")

    model_config = {"json_schema_extra": {"examples": [{"message": "Write about an Apple."}]}}


class BatchChatRequest(BaseModel):
    messages: list[str] = Field(..., min_length=1, max_length=20)
    system: str = Field("You are a helpful assistant.", max_length=4000)
    model: str | None = None


class ChatResponse(BaseModel):
    reply: str
    model: str


class BatchChatResponse(BaseModel):
    results: list[ChatResponse]


class HealthResponse(BaseModel):
    status: str
    api_key_configured: bool


class ModelInfoResponse(BaseModel):
    name: str
    provider: str
    default_model: str
    api_key_env: str
    note: str
