from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from ..models import Controller
from ..schemas import ControllerCreate, ControllerResponse
from ..auth import get_current_user, optional_auth
from ..models import User

router = APIRouter()

@router.get("/controllers", response_model=List[ControllerResponse])
async def list_controllers(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """List all known controllers"""
    query = db.query(Controller)
    
    if search:
        search_filter = f"%{search}%"
        query = query.filter(
            (Controller.name.ilike(search_filter)) |
            (Controller.manufacturer.ilike(search_filter))
        )
    
    controllers = query.offset(skip).limit(limit).all()
    return controllers

@router.get("/controllers/{controller_id}", response_model=ControllerResponse)
async def get_controller(controller_id: int, db: Session = Depends(get_db)):
    """Get controller by ID"""
    controller = db.query(Controller).filter(Controller.id == controller_id).first()
    
    if not controller:
        raise HTTPException(status_code=404, detail="Controller not found")
    
    return controller

@router.get("/controllers/lookup/{vid}/{pid}", response_model=ControllerResponse)
async def lookup_controller(vid: str, pid: str, db: Session = Depends(get_db)):
    """Lookup controller by VID/PID"""
    controller = db.query(Controller).filter(
        Controller.vid == vid.lower(),
        Controller.pid == pid.lower()
    ).first()
    
    if not controller:
        raise HTTPException(status_code=404, detail="Controller not found")
    
    return controller

@router.post("/controllers", response_model=ControllerResponse, status_code=status.HTTP_201_CREATED)
async def create_controller(
    controller: ControllerCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new controller entry"""
    
    # Check if already exists
    existing = db.query(Controller).filter(
        Controller.vid == controller.vid.lower(),
        Controller.pid == controller.pid.lower()
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Controller already exists")
    
    db_controller = Controller(
        vid=controller.vid.lower(),
        pid=controller.pid.lower(),
        name=controller.name,
        manufacturer=controller.manufacturer,
        image_url=controller.image_url
    )
    
    db.add(db_controller)
    db.commit()
    db.refresh(db_controller)
    
    return db_controller