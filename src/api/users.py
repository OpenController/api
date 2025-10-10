from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List
from ..database import get_db
from ..models import User, Mapping
from ..schemas import UserResponse, MappingResponse
from ..auth import get_current_user

router = APIRouter()

@router.get("/users/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current authenticated user info"""
    return current_user

@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get user by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user

@router.get("/users/{user_id}/mappings", response_model=List[MappingResponse])
async def get_user_mappings(
    user_id: int,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Get all mappings by a user"""
    mappings = db.query(Mapping).filter(
        Mapping.author_id == user_id
    ).order_by(desc(Mapping.created_at)).offset(skip).limit(limit).all()
    
    return mappings

@router.get("/users/leaderboard", response_model=List[UserResponse])
async def get_leaderboard(limit: int = 100, db: Session = Depends(get_db)):
    """Get top users by reputation"""
    users = db.query(User).order_by(desc(User.reputation)).limit(limit).all()
    return users