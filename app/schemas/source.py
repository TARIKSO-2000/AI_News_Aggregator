from pydantic import BaseModel


class SourceCreate(BaseModel):
    name: str
    url: str
    source_type: str = "rss"


class SourceRead(SourceCreate):
    id: int
    is_active: bool

    model_config = {"from_attributes": True}
