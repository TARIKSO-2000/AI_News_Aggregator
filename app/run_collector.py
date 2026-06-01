from app.database import SessionLocal
from app.services.rss_collector import collect_rss_articles


if __name__ == "__main__":
    db = SessionLocal()

    try:
        articles_added = collect_rss_articles(db)
        print(f"{articles_added} articles added.")
    finally:
        db.close()