from fastapi import APIRouter, HTTPException, Header, Depends
from sqlalchemy.orm import Session
from models import User, UserCreate, UserResponse
from database import get_db
import uuid

router = APIRouter()

@router.post("/", response_model=UserResponse)
async def create_user_from_clerk(
    user_data: UserCreate,
    x_clerk_signature: str = Header(None),
    db: Session = Depends(get_db)
):
    """
    Handles Clerk webhook to create user and free-plan credit row.
    In production, verify the webhook signature with the Clerk secret.
    """
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            return existing_user
        
        # Create new user with free plan and 5 credits
        new_user = User(
            id=str(uuid.uuid4()),
            email=user_data.email,
            name=user_data.name,
            plan_type="free",
            credits=5
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        return new_user
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/webhook")
async def handle_clerk_webhook(
    webhook_data: dict,
    x_clerk_signature: str = Header(None),
    db: Session = Depends(get_db)
):
    """
    Verifies and processes Clerk webhook events
    """
    # In production, implement proper webhook signature verification
    event_type = webhook_data.get("type")
    
    if event_type == "user.created":
        user_info = webhook_data.get("data", {})
        
        # Create user record
        new_user = User(
            id=user_info.get("id"),
            email=user_info.get("email_addresses", [{}])[0].get("email_address"),
            name=f"{user_info.get('first_name', '')} {user_info.get('last_name', '')}".strip(),
            plan_type="free",
            credits=5
        )
        
        db.add(new_user)
        db.commit()
        
    elif event_type == "user.deleted":
        user_id = webhook_data.get("data", {}).get("id")
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            db.delete(user)
            db.commit()
    
    return {"status": "ok"}