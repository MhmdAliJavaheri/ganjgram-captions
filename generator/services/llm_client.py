import requests
from django.conf import settings


def chat(messages, temperature=0.7, max_tokens=800):
    provider = settings.LLM_PROVIDER.lower()
    if provider == "ollama":
        return _chat_ollama(messages, temperature, max_tokens)
    return _chat_openai(messages, temperature, max_tokens)


def _chat_openai(messages, temperature, max_tokens):
    api_key = settings.OPENAI_API_KEY
    model = settings.OPENAI_MODEL
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {"model": model, "messages": messages, "temperature": float(temperature), "max_tokens": int(max_tokens)}
    r = requests.post(url, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    data = r.json()
    return data["choices"][0]["message"]["content"]


def _chat_ollama(messages, temperature, max_tokens):
    base = settings.OLLAMA_BASE_URL.rstrip("/")
    model = settings.OLLAMA_MODEL
    url = f"{base}/api/chat"
    payload = {"model": model, "messages": messages,
               "options": {"temperature": float(temperature), "num_predict": int(max_tokens)}, "stream": False}
    r = requests.post(url, json=payload, timeout=120)
    r.raise_for_status()
    data = r.json()
    if "message" in data and "content" in data["message"]:
        return data["message"]["content"]
    return "".join([m.get("content", "") for m in data.get("messages", [])])
