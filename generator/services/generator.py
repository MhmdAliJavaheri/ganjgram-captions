import json, re
from .llm_client import chat
from .prompts import SYSTEM_PROMPT, build_user_prompt


def generate_captions(title, description, tone, keywords, variants=3, temperature=0.7):
    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": build_user_prompt(title, description, tone, keywords, variants)}]
    raw = chat(messages, temperature=temperature, max_tokens=1000)
    data = _extract_json(raw)
    _validate_schema(data)
    return data


def _extract_json(text: str):
    try:
        return json.loads(text)
    except Exception:
        pass
    m = re.search(r'```(?:json)?\s*(\{[\s\S]*?\})\s*```', text)
    if m:
        return json.loads(m.group(1))
    m = re.search(r'(\{[\s\S]*\})', text)
    if m:
        return json.loads(m.group(1))
    raise ValueError("مدل خروجي JSON معتبر نداد.")


def _validate_schema(data: dict):
    if not isinstance(data, dict):
        raise ValueError("ساختار خروجي بايد JSON object باشد.")
    for key in ["captions", "hashtags", "cta", "alt_text"]:
        if key not in data:
            raise ValueError(f"کليد مورد انتظار '{key}' يافت نشد.")
    if not isinstance(data["captions"], list) or not data["captions"]:
        raise ValueError("captions بايد آرايه غيرخالي باشد.")
    if not isinstance(data["hashtags"], list) or not data["hashtags"]:
        raise ValueError("hashtags بايد آرايه غيرخالي باشد.")
    if not isinstance(data["cta"], str) or not data["cta"].strip():
        raise ValueError("cta بايد رشته غيرخالي باشد.")
    if not isinstance(data["alt_text"], str) or not data["alt_text"].strip():
        raise ValueError("alt_text بايد رشته غيرخالي باشد.")
