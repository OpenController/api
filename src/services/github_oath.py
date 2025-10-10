import httpx
from fastapi import HTTPException
from ..config import settings
from ..models import User
from ..schemas import UserCreate
from sqlalchemy.orm import Session

async def exchange_code_for_token(code: str) -> str:
    """Exchange GitHub OAuth code for access token"""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://github.com/login/oauth/access_token",
            headers={"Accept": "application/json"},
            data={
                "client_id": settings.GITHUB_CLIENT_ID,
                "client_secret": settings.GITHUB_CLIENT_SECRET,
                "code": code,
                "redirect_uri": settings.GITHUB_REDIRECT_URI
            }
        )
        
        if response.status_code != 200:
            raise HTTPException(status_code=400, detail="Failed to exchange code")
        
        data = response.json()
        return data.get("access_token")

async def get_github_user(access_token: str) -> dict:
    """Get GitHub user info from access token"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://api.github.com/user",
            headers={
                "Authorization": f"Bearer {access_token}",
                "Accept": "application/json"
            }
        )
        
        if response.status_code != 200:
            raise HTTPException(status_code=400, detail="Failed to get user info")
        
        return response.json()

def get_or_create_user(github_data: dict, db: Session) -> User:
    """Get existing user or create new one from GitHub data"""
    
    # Try to find existing user
    user = db.query(User).filter(User.github_id == github_data["id"]).first()
    
    if user:
        # Update existing user info
        user.github_username = github_data["login"]
        user.email = github_data.get("email")
        user.avatar_url = github_data.get("avatar_url")
        db.commit()
        db.refresh(user)
        return user
    
    # Create new user
    new_user = User(
        github_id=github_data["id"],
        github_username=github_data["login"],
        email=github_data.get("email"),
        avatar_url=github_data.get("avatar_url"),
        reputation=0
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user