from datetime import datetime, timedelta

import feedparser
from sqlalchemy.orm import Session

from app.models.article import Article
from app.models.source import Source

from app.services.web_scraper import extract_article_content
def get_published_date(entry):
    if entry.get("published_parsed"):
        return datetime(*entry.published_parsed[:6])

    return None


def is_from_last_week(published_at):
    if published_at is None:
        return False

    one_week_ago = datetime.utcnow() - timedelta(days=7)

    return published_at >= one_week_ago


def collect_rss_articles(db: Session):
    sources = (
        db.query(Source)
        .filter(Source.is_active.is_(True))
        .filter(Source.source_type == "rss")
        .all()
    )

    articles_added = 0

    for source in sources:
        feed = feedparser.parse(source.url)

        for entry in feed.entries:
            article_url = entry.get("link") or entry.get("id")
            title = entry.get("title")
            published_at = get_published_date(entry)

            if not article_url or not title:
                continue

            if not is_from_last_week(published_at):
                continue

            existing_article = (
                db.query(Article)
                .filter(Article.url == article_url)
                .first()
            )

            if existing_article:
                continue

            article = Article(
                source_id=source.id,
                title=title,
                url=article_url,
                content=extract_article_content(article_url),
                published_at=published_at,
            )

            db.add(article)
            articles_added += 1

    db.commit()

    return articles_added