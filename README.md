# AI News Aggregator

A pipeline that collects AI news from RSS feeds, scores articles by importance using a local LLM, and sends a weekly email digest with the top 10 articles.

## How it works

```
RSS feeds → collect articles → score with LLM (qwen3:4b) → summarize top 10 with LLM (qwen3:4b) → send email
```

## Stack

- **FastAPI** — REST API to browse articles
- **SQLAlchemy + PostgreSQL** — database
- **feedparser + trafilatura** — RSS collection and article scraping
- **Ollama** — local LLM runtime (runs models on your machine, no API cost)
- **qwen3:4b** — LLM used for both scoring and summarization
- **Resend** — email delivery

## Setup

### 1. Start the database

```bash
docker compose up -d
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

Copy `.env.example` to `.env` and fill in your values:

```
APP_NAME=AI News Aggregator
APP_ENV=development
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/ai_news
RESEND_API_KEY=re_xxxxxxxxxxxx
DIGEST_EMAIL_TO=your@email.com
```

### 4. Seed RSS sources

```bash
python -m app.seed_sources
```

## Usage

### Collect articles

```bash
python -m app.run_collector
```

### Score articles

```bash
python -m app.run_scoring
```

### Send digest email

```bash
python -m app.run_digest
```

### Start the API

```bash
uvicorn app.main:app --reload
```

API docs available at `http://localhost:8000/docs`

## RSS Sources

| Source | Type |
|--------|------|
| OpenAI News | Research lab |
| Hugging Face Blog | Research lab |
| Google Research Blog | Research lab |
| NVIDIA Blog | Industry |
| DeepMind Blog | Research lab |
| Anthropic News | Research lab |
| TechCrunch AI | News |
| VentureBeat AI | News |
| The Verge AI | News |
| MIT News AI | Research |

## Scoring scale

| Score | Label | Description |
|-------|-------|-------------|
| 9-10 | Breaking | Major breakthrough or industry news |
| 7-8 | Important | Significant research or announcement |
| 4-6 | Noteworthy | Useful AI news |
| 0-3 | Minor | Weak relevance or minor news |
