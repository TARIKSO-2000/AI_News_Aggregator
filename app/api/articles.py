from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.article import Article
from app.schemas.article import ArticleRead

router = APIRouter(prefix="/articles", tags=["articles"])


@router.get("", response_model=list[ArticleRead])
def list_articles(db: Session = Depends(get_db)):
    return (
        db.query(Article)
        .order_by(Article.published_at.desc())
        .all()
    )