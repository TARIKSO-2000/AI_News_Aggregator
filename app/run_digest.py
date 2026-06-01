from app.agents.digest_agent import build_digest
from app.database import SessionLocal
from app.services.email_service import send_digest


if __name__ == "__main__":
    db = SessionLocal()

    try:
        articles = build_digest(db)
        send_digest(articles)
        print(f"Digest sent with {len(articles)} articles.")
    finally:
        db.close()
