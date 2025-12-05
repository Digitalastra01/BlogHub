from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from app.api import deps
from app.models.comment import Comment
from app.models.post import Post
from app.models.user import User
from app.schemas.comment import Comment as CommentSchema

router = APIRouter()

@router.delete("/{id}", response_model=CommentSchema)
async def delete_comment(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Delete a comment.
    Only the author of the comment OR the owner of the post can delete the comment.
    """
    # Fetch comment with post to check post owner
    result = await db.execute(
        select(Comment)
        .options(selectinload(Comment.post))
        .where(Comment.id == id)
    )
    comment = result.scalars().first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    
    # Check permissions
    is_comment_owner = comment.owner_id == current_user.id
    is_post_owner = comment.post.owner_id == current_user.id
    
    if not (is_comment_owner or is_post_owner):
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    await db.delete(comment)
    await db.commit()
    return comment
