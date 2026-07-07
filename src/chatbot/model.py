"""OpenAI chatbot core (converted from A_Simple_Chatbot.ipynb).

The notebook created an ``OpenAI`` client and called
``chat.completions.create`` with a system + user message. This module keeps
that logic but reads the API key from the ``OPENAI_API_KEY`` environment
variable instead of hardcoding it (the notebook had the key inline -- never do
that).
"""

from __future__ import annotations

import os
from dataclasses import dataclass

DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-5-nano")
DEFAULT_SYSTEM = "You are a helpful assistant."


class MissingAPIKeyError(RuntimeError):
    """Raised when OPENAI_API_KEY is not configured."""


@dataclass
class ChatReply:
    reply: str
    model: str


class ChatBot:
    """Thin wrapper around the OpenAI Chat Completions API."""

    def __init__(self, model: str = DEFAULT_MODEL) -> None:
        self.model = model
        self._client = None  # lazy so the app imports without a key

    def _get_client(self):
        if self._client is None:
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise MissingAPIKeyError(
                    "OPENAI_API_KEY environment variable is not set. "
                    "Export your OpenAI key before calling /predict."
                )
            from openai import OpenAI

            self._client = OpenAI(api_key=api_key)
        return self._client

    def chat(self, message: str, system: str = DEFAULT_SYSTEM, model: str | None = None) -> ChatReply:
        """Send one user message and return the assistant's reply."""
        client = self._get_client()
        use_model = model or self.model
        completion = client.chat.completions.create(
            model=use_model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": message},
            ],
        )
        return ChatReply(reply=completion.choices[0].message.content or "", model=use_model)


_BOT: ChatBot | None = None


def get_bot() -> ChatBot:
    global _BOT
    if _BOT is None:
        _BOT = ChatBot()
    return _BOT
