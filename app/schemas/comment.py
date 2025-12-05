from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    pass

class CommentUpdate(CommentBase):
    pass

class CommentInDBBase(CommentBase):
    id: int
    post_id: int
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class Comment(CommentInDBBase):
    pass
