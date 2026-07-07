# Simple Chatbot API (OpenAI)

A runnable **FastAPI** service that wraps an OpenAI chat model, converted from
the original `A_Simple_Chatbot.ipynb` notebook. POST a message, get the
assistant's reply — with interactive Swagger docs.

> The original notebook is preserved untouched at
> [`A_Simple_Chatbot.ipynb`](./A_Simple_Chatbot.ipynb).

---

## ⚠️ Requires your own OpenAI API key

This service calls the **OpenAI API**, so — unlike a self-contained ML model —
it cannot run "out of the box" for a stranger. You must supply your **own** key:

```bash
export OPENAI_API_KEY=sk-...           # your key
export OPENAI_MODEL=gpt-5-nano         # optional; default matches the notebook
```

The endpoints return a clean **503** (not a crash) if no key is set, so the app
still starts and `/health`, `/model/info`, `/docs` work without one.

> **Security:** the original notebook contained a **hardcoded OpenAI key**. It
> has been removed here (the key is read from the environment). If that key was
> ever real, **revoke it** — it is visible in the notebook's git history.

---

## Quickstart

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
uvicorn app.main:app --reload
# open http://127.0.0.1:8000/docs
```

Run the tests (live call is skipped unless a key is set):

```bash
pip install -r requirements-dev.txt
pytest
```

---

## Endpoints

| Method | Path             | Description                                     |
|--------|------------------|-------------------------------------------------|
| GET    | `/health`        | Liveness + whether an API key is configured.    |
| GET    | `/model/info`    | Provider, default model, key env var.           |
| POST   | `/predict`       | Send one message (alias: `POST /chat`).         |
| POST   | `/predict/batch` | Send several messages.                          |
| GET    | `/docs`          | Interactive Swagger UI.                         |

### curl

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H 'Content-Type: application/json' \
  -d '{"message":"Write about an Apple.","system":"You are a helpful assistant."}'
```

```json
{ "reply": "An apple sits on the kitchen sill...", "model": "gpt-5-nano" }
```

### Python

```python
import requests
r = requests.post("http://127.0.0.1:8000/predict", json={"message": "Hello!"})
print(r.json()["reply"])
```

---

## Model & honest notes

- **Model:** OpenAI Chat Completions (default `gpt-5-nano`, the model the
  notebook used — override with `OPENAI_MODEL`). Make sure your account has
  access to whichever model you set.
- **No training / no dataset / no committed artifact** — this is a thin API
  wrapper, so there is nothing to train and no accuracy metric. The "model"
  lives on OpenAI's servers.
- **Not free / not offline:** each request costs OpenAI tokens and needs
  internet.
- **Tested without a key:** app import, `/health`, `/model/info`, `/docs`,
  request validation, and the missing-key 503 path are all verified. The actual
  chat round-trip (`test_live_chat`) is skipped unless `OPENAI_API_KEY` is set —
  it was not run here because I don't have your key.

---

## Project layout

```
.
├── app/                    # FastAPI service (main.py, schemas.py)
├── src/chatbot/model.py    # OpenAI client wrapper (key from env)
├── notebooks/simple_chatbot.py   # clean importable conversion of the notebook
├── tests/test_api.py       # structural tests (+ skipped live test)
├── A_Simple_Chatbot.ipynb  # ORIGINAL notebook (untouched)
├── requirements.txt
└── pyproject.toml
```
