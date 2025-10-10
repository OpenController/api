from pydantic import BaseModel, Field, validator
from typing import Optional, Dict, Any
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    github_username: str
    email: Optional[str] = None
    avatar_url: Optional[str] = None

class UserCreate(UserBase):
    github_id: int

class UserResponse(UserBase):
    id: int
    reputation: int
    is_verified: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Controller Schemas
class ControllerBase(BaseModel):
    vid: str = Field(..., pattern=r"^0x[0-9a-fA-F]{4}$")
    pid: str = Field(..., pattern=r"^0x[0-9a-fA-F]{4}$")
    name: str
    manufacturer: Optional[str] = None
    image_url: Optional[str] = None

class ControllerCreate(ControllerBase):
    pass

class ControllerResponse(ControllerBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Mapping Schemas
class MappingBase(BaseModel):
    description: Optional[str] = None
    mapping_data: Dict[str, Any]

class MappingCreate(MappingBase):
    controller_id: int
    version: str = "1.0"
    
    @validator('mapping_data')
    def validate_mapping_structure(cls, v):
        required_keys = ['version', 'controller', 'inputs']
        if not all(key in v for key in required_keys):
            raise ValueError(f'Mapping must contain: {required_keys}')
        return v

class MappingResponse(MappingBase):
    id: int
    controller_id: int
    author_id: int
    version: str
    reputation_score: int
    download_count: int
    is_verified: bool
    is_approved: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class MappingWithDetails(MappingResponse):
    controller: ControllerResponse
    author: UserResponse

# Vote Schemas
class VoteCreate(BaseModel):
    mapping_id: int
    vote_type: str = Field(..., pattern="^(up|down)$")

class VoteResponse(BaseModel):
    id: int
    user_id: int
    mapping_id: int
    vote_type: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Report Schemas
class ReportCreate(BaseModel):
    mapping_id: int
    reason: str = Field(..., pattern="^(broken|malicious|duplicate|other)$")
    description: Optional[str] = None

class ReportResponse(BaseModel):
    id: int
    mapping_id: int
    user_id: int
    reason: str
    description: Optional[str]
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[int] = None