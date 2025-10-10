from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Vote, Mapping, User, Report
from ..schemas import VoteCreate, VoteResponse, ReportCreate, ReportResponse
from ..auth import get_current_user
from ..services.reputation_engine import update_reputation
from ..config import settings

router = APIRouter()

@router.post("/vote", response_model=VoteResponse, status_code=status.HTTP_201_CREATED)
async def vote_mapping(
    vote: VoteCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Vote on a mapping (up or down)"""
    
    # Check if mapping exists
    mapping = db.query(Mapping).filter(Mapping.id == vote.mapping_id).first()
    if not mapping:
        raise HTTPException(status_code=404, detail="Mapping not found")
    
    # Check if user already voted
    existing_vote = db.query(Vote).filter(
        Vote.user_id == current_user.id,
        Vote.mapping_id == vote.mapping_id
    ).first()
    
    if existing_vote:
        # Update existing vote
        old_vote_type = existing_vote.vote_type
        existing_vote.vote_type = vote.vote_type
        db.commit()
        
        # Update reputation
        update_reputation(mapping, old_vote_type, vote.vote_type, db)
        
        return existing_vote
    else:
        # Create new vote
        db_vote = Vote(
            user_id=current_user.id,
            mapping_id=vote.mapping_id,
            vote_type=vote.vote_type
        )
        db.add(db_vote)
        db.commit()
        db.refresh(db_vote)
        
        # Update reputation
        update_reputation(mapping, None, vote.vote_type, db)
        
        return db_vote

@router.delete("/vote/{mapping_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_vote(
    mapping_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Remove your vote from a mapping"""
    
    vote = db.query(Vote).filter(
        Vote.user_id == current_user.id,
        Vote.mapping_id == mapping_id
    ).first()
    
    if not vote:
        raise HTTPException(status_code=404, detail="Vote not found")
    
    # Get mapping for reputation update
    mapping = db.query(Mapping).filter(Mapping.id == mapping_id).first()
    
    vote_type = vote.vote_type
    db.delete(vote)
    db.commit()
    
    # Update reputation
    update_reputation(mapping, vote_type, None, db)
    
    return None

@router.post("/report", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
async def report_mapping(
    report: ReportCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Report a problematic mapping"""
    
    # Check if mapping exists
    mapping = db.query(Mapping).filter(Mapping.id == report.mapping_id).first()
    if not mapping:
        raise HTTPException(status_code=404, detail="Mapping not found")
    
    # Check if user already reported this mapping
    existing_report = db.query(Report).filter(
        Report.user_id == current_user.id,
        Report.mapping_id == report.mapping_id
    ).first()
    
    if existing_report:
        raise HTTPException(status_code=400, detail="You already reported this mapping")
    
    # Create report
    db_report = Report(
        mapping_id=report.mapping_id,
        user_id=current_user.id,
        reason=report.reason,
        description=report.description
    )
    
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    
    return db_report