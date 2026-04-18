from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models import User, CreditBalanceResponse
from database import get_db

router = APIRouter()

@router.get("/{user_id}/balance", response_model=CreditBalanceResponse)
async def get_user_balance(user_id: str, db: Session = Depends(get_db)):
    """
    Get user credits balance and plan type
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return CreditBalanceResponse(
        credits=user.credits,
        plan_type=user.plan_type
    )

@router.patch("/{user_id}/credits")
async def update_user_credits(
    user_id: str, 
    credits_change: int, 
    db: Session = Depends(get_db)
):
    """
    Update user credits (for internal use and cron jobs)
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.credits += credits_change
    db.commit()
    db.refresh(user)
    
    return {"credits": user.credits}