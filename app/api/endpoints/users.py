from fastapi import APIRouter, Depends, HTTPException
from app.api.endpoints.auth import oauth2_scheme

router = APIRouter()

@router.get("/me")
async def get_current_user(token: str = Depends(oauth2_scheme)):
    return {"id": "user-1", "email": "user@example.com", "plan": "free"}

@router.put("/me")
async def update_user(token: str = Depends(oauth2_scheme), name: str = None):
    return {"id": "user-1", "name": name or "User"}
