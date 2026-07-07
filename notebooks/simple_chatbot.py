"""Clean, importable conversion of ``A_Simple_Chatbot.ipynb``.

The notebook created an OpenAI client (with a hardcoded key -- removed here) and
asked the model to "Write about an Apple." This script does the same using the
refactored :mod:`chatbot` package, reading the key from ``OPENAI_API_KEY``.

Run:  OPENAI_API_KEY=sk-... python notebooks/simple_chatbot.py
"""

from __future__ import annotations

from chatbot.model import ChatBot


def main() -> None:
    bot = ChatBot()
    result = bot.chat("Write about an Apple.")
    print(f"[model: {result.model}]\n")
    print(result.reply)


if __name__ == "__main__":
    main()
