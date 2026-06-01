import json

import httpx
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.models.article import Article


class ArticleSummary(BaseModel):
    summary: str


SUMMARY_PROMPT = """
You are an AI news editor writing a weekly digest.

Summarize the following AI news article in 2-3 clear sentences.
Focus on what happened, why it matters, and who it impacts.

Article title: {title}

Article content:
{content}

Respond with a JSON object containing:
- "summary": your 2-3 sentence summary
"""


def summarize_article(article: Article) -> ArticleSummary:
    prompt = SUMMARY_PROMPT.format(
        title=article.title,
        content=article.content or "",
    )

    response = httpx.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen3:4b",
            "prompt": prompt,
            "format": ArticleSummary.model_json_schema(),
            "stream": False,
            "think": False,
            "options": {"temperature": 0},
        },
        timeout=120.0,
    )

    response.raise_for_status()

    ollama_data = response.json()
    summary_data = json.loads(ollama_data["response"])

    return ArticleSummary.model_validate(summary_data)


def build_digest(db: Session) -> list[Article]:
    top_articles = (
        db.query(Article)
        .filter(Article.score > 0)
        .order_by(Article.score.desc())
        .limit(10)
        .all()
    )

    for article in top_articles:
        if article.summary is not None:
            print(f"[{article.score}/10] {article.title} (already summarized, skipping)")
            continue

        result = summarize_article(article)
        article.summary = result.summary
        print(f"[{article.score}/10] {article.title}")
        print(f"  {result.summary}")
        print()

    db.commit()

    return top_articles
