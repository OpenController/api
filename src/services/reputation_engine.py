from sqlalchemy.orm import Session
from ..models import Mapping, User
from ..config import settings

def should_auto_approve(user: User) -> bool:
    """Determine if user's uploads should be auto-approved"""
    return (
        user.reputation >= settings.AUTO_APPROVE_REPUTATION or
        user.is_verified or
        user.is_admin
    )

def update_reputation(mapping: Mapping, old_vote: str, new_vote: str, db: Session):
    """Update mapping and author reputation based on vote change"""
    
    # Calculate reputation delta
    delta = 0
    
    if old_vote == "up":
        delta -= settings.VOTE_UP_VALUE
    elif old_vote == "down":
        delta -= settings.VOTE_DOWN_VALUE
    
    if new_vote == "up":
        delta += settings.VOTE_UP_VALUE
    elif new_vote == "down":
        delta += settings.VOTE_DOWN_VALUE
    
    # Update mapping reputation
    mapping.reputation_score += delta
    
    # Update author reputation
    author = db.query(User).filter(User.id == mapping.author_id).first()
    if author:
        author.reputation += delta
    
    # Check if user reached verified status
    if author and author.reputation >= settings.VERIFIED_CONTRIBUTOR_REPUTATION:
        author.is_verified = True
    
    db.commit()