# CaptionCraft — Persian Caption & Hashtag Generator (MVP)
Django MVP that generates Persian captions, hashtags, CTA, and ALT using an LLM. Supports OpenAI or local Ollama.

## Quickstart
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # set your keys
python manage.py migrate
python manage.py runserver 0.0.0.0:8000

## Env
LLM_PROVIDER=openai|ollama
OPENAI_API_KEY=... (if openai)
OPENAI_MODEL=gpt-4o-mini
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
FREE_DAILY_LIMIT=3
