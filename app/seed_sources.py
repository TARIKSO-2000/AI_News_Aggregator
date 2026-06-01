from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.source import Source


RSS_SOURCES = [
    {
        "name": "OpenAI News",
        "url": "https://openai.com/news/rss.xml",
        "source_type": "rss",
    },
    {
        "name": "Hugging Face Blog",
        "url": "https://huggingface.co/blog/feed.xml",
        "source_type": "rss",
    },
    {
        "name": "Google Research Blog",
        "url": "https://research.google/blog/rss/",
        "source_type": "rss",
    },
    {
        "name": "NVIDIA Blog",
        "url": "https://blogs.nvidia.com/feed/",
        "source_type": "rss",
    },
    {
        "name": "DeepMind Blog",
        "url": "https://deepmind.google/blog/rss.xml",
        "source_type": "rss",
    },
    {
        "name": "Anthropic News",
        "url": "https://www.anthropic.com/news/rss",
        "source_type": "rss",
    },
    {
        "name": "TechCrunch AI",
        "url": "https://techcrunch.com/category/artificial-intelligence/feed/",
        "source_type": "rss",
    },
    {
        "name": "VentureBeat AI",
        "url": "https://venturebeat.com/category/ai/feed/",
        "source_type": "rss",
    },
    {
        "name": "The Verge AI",
        "url": "https://www.theverge.com/ai-artificial-intelligence/rss/index.xml",
        "source_type": "rss",
    },
    {
        "name": "MIT News AI",
        "url": "https://news.mit.edu/topic/artificial-intelligence2/feed",
        "source_type": "rss",
    },
]


def seed_sources(db: Session):
    for source_data in RSS_SOURCES:
        existing_source = (
            db.query(Source)
            .filter(Source.url == source_data["url"])
            .first()
        )

        if existing_source is None:
            db.add(Source(**source_data))

    db.commit()


if __name__ == "__main__":
    db = SessionLocal()

    try:
        seed_sources(db)
        print("RSS sources added successfully.")
    finally:
        db.close()