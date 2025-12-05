from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    pass

class PostUpdate(PostBase):
    pass

class PostInDBBase(PostBase):
    id: int
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class Post(PostInDBBase):
    pass
