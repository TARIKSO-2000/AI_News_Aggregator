import json

import httpx
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.models.article import Article

class ArticleScore(BaseModel):
    score: int = Field(ge=0, le=10)
    reason: str

SCORING_PROMPT = """
You are an AI news editor. Analyze the article below and score its importance to the AI field.

Scoring scale:
- 0-3: weak relevance or minor news (e.g. minor library update, opinion piece...)
- 4-6: useful AI news (e.g. new tool release, interesting research...)
- 7-8: important AI announcement or research (e.g. significant model release, major paper...)
- 9-10: major breakthrough or major industry news (e.g. GPT-4 level release, landmark research...)

Article title: {title}

Article content:
{content}

Respond with a JSON object containing:
- "score": an integer from 0 to 10 reflecting the article's importance
- "reason": a 1-2 sentence explanation of why you gave that score
"""


def score_article(article: Article) -> ArticleScore:
    prompt = SCORING_PROMPT.format(
        title=article.title,
        content=article.content or "",
    )

    response = httpx.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen3:4b",
            "prompt": prompt,
            "format": ArticleScore.model_json_schema(),
            "stream": False,
            "think": False,
            "options": {"temperature": 0},
        },
        timeout=120.0,
    )

    response.raise_for_status()

    ollama_data = response.json()
    score_data = json.loads(ollama_data["response"])

    return ArticleScore.model_validate(score_data)

def score_articles(db: Session) -> int:
    articles = (
        db.query(Article)
        .filter(Article.score_reason.is_(None))
        .order_by(Article.id)
        .all()
    )

    for article in articles:
        result = score_article(article)

        article.score = result.score
        article.score_reason = result.reason

        print(f"[{article.id}] {article.title}")
        print(f"  Score : {result.score}/10")
        print(f"  Reason: {result.reason}")
        print()

    db.commit()

    return len(articles)
