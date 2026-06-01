from datetime import datetime

from pydantic import BaseModel


class ArticleRead(BaseModel):
    id: int
    source_id: int
    title: str
    url: str
    content: str | None
    published_at: datetime | None
    created_at: datetime

    model_config = {"from_attributes": True}