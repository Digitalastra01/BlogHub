from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from app.api import deps
from app.models.post import Post
from app.models.user import User
from app.models.like import Like
from app.models.comment import Comment
from app.schemas.post import PostCreate, Post as PostSchema, PostUpdate
from app.schemas.comment import CommentCreate, Comment as CommentSchema

router = APIRouter()

@router.get("/", response_model=List[PostSchema])
async def read_posts(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve posts.
    """
    result = await db.execute(select(Post).offset(skip).limit(limit))
    posts = result.scalars().all()
    return posts

@router.post("/", response_model=PostSchema)
async def create_post(
    *,
    db: AsyncSession = Depends(deps.get_db),
    post_in: PostCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Create new post.
    """
    post = Post(
        title=post_in.title,
        content=post_in.content,
        owner_id=current_user.id,
    )
    db.add(post)
    await db.commit()
    await db.refresh(post)
    return post

@router.get("/{id}", response_model=PostSchema)
async def read_post(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
) -> Any:
    """
    Get post by ID.
    """
    result = await db.execute(select(Post).where(Post.id == id))
    post = result.scalars().first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.delete("/{id}", response_model=PostSchema)
async def delete_post(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Delete a post. Only owner can delete.
    """
    result = await db.execute(select(Post).where(Post.id == id))
    post = result.scalars().first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    await db.delete(post)
    await db.commit()
    return post

@router.post("/{id}/like")
async def like_post(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Like or unlike a post.
    """
    result = await db.execute(select(Post).where(Post.id == id))
    post = result.scalars().first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Check if already liked
    result = await db.execute(select(Like).where(Like.user_id == current_user.id, Like.post_id == id))
    like = result.scalars().first()
    
    if like:
        # Unlike
        await db.delete(like)
        await db.commit()
        return {"message": "Unliked"}
    else:
        # Like
        like = Like(user_id=current_user.id, post_id=id)
        db.add(like)
        await db.commit()
        return {"message": "Liked"}

@router.post("/{id}/comments", response_model=CommentSchema)
async def create_comment(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    comment_in: CommentCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Create a comment on a post.
    """
    result = await db.execute(select(Post).where(Post.id == id))
    post = result.scalars().first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    comment = Comment(
        content=comment_in.content,
        post_id=id,
        owner_id=current_user.id,
    )
    db.add(comment)
    await db.commit()
    await db.refresh(comment)
    return comment
