from app.agents.scoring_agent import score_articles
from app.database import SessionLocal


if __name__ == "__main__":
    db = SessionLocal()

    try:
        articles_scored = score_articles(db)
        print(f"{articles_scored} articles scored.")
    finally:
        db.close()